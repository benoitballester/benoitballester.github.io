#!/usr/bin/env python3
"""Cache abstracts separately from generated citations. Requires Python 3 and Ruby."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from html import escape, unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import time
import unicodedata
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "_data/publication_abstracts.json"
USER_AGENT = "RegulatoryBioinformaticsWebsite/1.0 (publication abstract metadata)"


class AbstractHTML(HTMLParser):
    """Keep scientific formatting, without importing scripts or HTML attributes."""

    ALLOWED = {"p", "br", "strong", "b", "em", "i", "sub", "sup", "ul", "ol", "li"}
    HEADINGS = {"title", "h1", "h2", "h3", "h4", "h5", "h6"}
    BLOCKED = {"script", "style", "iframe", "object"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.blocked = 0

    def handle_starttag(self, tag, attrs):
        tag = tag.split(":")[-1]
        if tag in self.BLOCKED:
            self.blocked += 1
        if self.blocked:
            return
        if tag in self.HEADINGS:
            self.parts.append("<p><strong>")
        elif tag in self.ALLOWED:
            self.parts.append("<" + tag + ">")

    def handle_endtag(self, tag):
        tag = tag.split(":")[-1]
        if tag in self.BLOCKED:
            self.blocked = max(0, self.blocked - 1)
            return
        if self.blocked:
            return
        if tag in self.HEADINGS:
            self.parts.append("</strong></p>")
        elif tag in self.ALLOWED and tag != "br":
            self.parts.append("</" + tag + ">")

    def handle_data(self, data):
        if not self.blocked:
            self.parts.append(escape(data))


def clean_abstract(text):
    parser = AbstractHTML()
    parser.feed(text)
    return "".join(parser.parts).strip()


def fetch_json(url):
    for attempt in range(2):
        try:
            request = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
            with urlopen(request, timeout=25) as response:
                return json.load(response)
        except HTTPError as error:
            if error.code == 404:
                return None
            if attempt:
                raise
        except (URLError, TimeoutError, ValueError):
            if attempt:
                raise
        time.sleep(1)


def doi_key(value):
    return "doi:" + value.removeprefix("doi:").lower()


def europe_pmc_batch(dois):
    query = " OR ".join('DOI:"' + doi + '"' for doi in dois)
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urlencode(
        {"query": query, "format": "json", "resultType": "core", "pageSize": 100}
    )
    payload = fetch_json(url) or {}
    expected = {doi_key(doi) for doi in dois}
    found = {}
    for result in payload.get("resultList", {}).get("result", []):
        doi = result.get("doi")
        abstract = result.get("abstractText", "")
        if not doi or doi_key(doi) not in expected or not abstract.strip():
            continue
        key = doi_key(doi)
        record = {
            "abstract": clean_abstract(abstract),
            "title": result.get("title", ""),
            "source": "Europe PMC",
            "source_url": "https://europepmc.org/article/" + result["source"] + "/" + result["id"],
            "retrieved_at": datetime.now(timezone.utc).date().isoformat(),
        }
        # Prefer the PubMed record over another index entry for the same DOI.
        if key not in found or result["source"] == "MED":
            found[key] = record
    return found


def crossref_abstract(doi):
    payload = fetch_json("https://api.crossref.org/works/" + quote(doi, safe="")) or {}
    result = payload.get("message", {})
    abstract = result.get("abstract", "")
    # Never attach a parent's abstract to a correction or a different paper.
    if result.get("DOI", "").lower() != doi.lower() or not abstract.strip():
        return {}
    return {doi_key(doi): {
        "abstract": clean_abstract(abstract),
        "title": next(iter(result.get("title", [])), ""),
        "source": "Crossref",
        "source_url": "https://doi.org/" + doi,
        "retrieved_at": datetime.now(timezone.utc).date().isoformat(),
    }}


def normalized_title(title):
    title = re.sub(r"<[^>]+>", "", unescape(title))
    title = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", title.lower())


def title_abstract(publication):
    """For entries without a DOI, require the same title, year and known author."""
    title = publication["title"]
    year = str(publication.get("date", ""))[:4]
    query = 'TITLE:"' + title.replace('"', "") + '" AND PUB_YEAR:' + year
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urlencode(
        {"query": query, "format": "json", "resultType": "core", "pageSize": 20}
    )
    payload = fetch_json(url) or {}
    for result in payload.get("resultList", {}).get("result", []):
        if normalized_title(result.get("title", "")) != normalized_title(title):
            continue
        if result.get("pubYear") != year or not result.get("abstractText", "").strip():
            continue
        if publication.get("authors") and "ballester" not in result.get("authorString", "").lower():
            continue
        return {"title:" + title: {
            "abstract": clean_abstract(result["abstractText"]),
            "title": result["title"],
            "source": "Europe PMC",
            "source_url": "https://europepmc.org/article/" + result["source"] + "/" + result["id"],
            "retrieved_at": datetime.now(timezone.utc).date().isoformat(),
        }}
    return {}


def save(records):
    temporary = OUTPUT.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(dict(sorted(records.items())), ensure_ascii=False, indent=2) + "\n")
    temporary.replace(OUTPUT)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Recheck cached abstracts as well as missing ones")
    args = parser.parse_args()
    citations = json.loads(subprocess.check_output(
        ["ruby", "-ryaml", "-rjson", "-e", "puts JSON.generate(YAML.load_file(ARGV[0]))",
         str(ROOT / "_data/citations.yaml")], text=True
    ))
    publications = [p for p in citations if p.get("section") == "publications"]
    dois = sorted({p["id"][4:] for p in publications if p.get("id", "").startswith("doi:")})
    records = json.loads(OUTPUT.read_text()) if OUTPUT.exists() else {}
    pending = [doi for doi in dois if args.refresh or not records.get(doi_key(doi), {}).get("abstract")]
    errors = []
    found = set()
    batches = [pending[i:i + 10] for i in range(0, len(pending), 10)]
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = [pool.submit(europe_pmc_batch, batch) for batch in batches]
        for future in as_completed(futures):
            try:
                result = future.result()
                records.update(result)
                found.update(result)
                save(records)
                print("Europe PMC: cached", len(result), "abstracts", flush=True)
            except Exception as error:
                errors.append("Europe PMC: " + str(error))
    missing = [doi for doi in pending if doi_key(doi) not in found]
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = {pool.submit(crossref_abstract, doi): doi for doi in missing}
        for future in as_completed(futures):
            try:
                result = future.result()
                records.update(result)
                save(records)
                if result:
                    print("Crossref: cached", futures[future], flush=True)
            except Exception as error:
                errors.append(futures[future] + ": " + str(error))
    without_doi = [p for p in publications if not p.get("id") and
                (args.refresh or "title:" + p["title"] not in records)]
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = {pool.submit(title_abstract, p): p["title"] for p in without_doi}
        for future in as_completed(futures):
            try:
                result = future.result()
                records.update(result)
                save(records)
                if result:
                    print("Europe PMC title match:", futures[future], flush=True)
            except Exception as error:
                errors.append(futures[future] + ": " + str(error))
    available = sum(bool(records.get(p.get("id") or "title:" + p["title"], {}).get("abstract"))
                    for p in publications)
    print("Abstracts available:", available, "of", len(publications), "publication entries.")
    for error in errors:
        print("Retrieval issue:", error)
    print("Cached abstracts are preserved when a lookup fails or returns no abstract.")


if __name__ == "__main__":
    main()
