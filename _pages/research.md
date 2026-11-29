---
title: "Projects"
layout: default
permalink: /research/
---

# Projects

Our research asks how the genome controls when and where genes are expressed, and how changes in gene regulation contribute to biological diversity and disease. We study regulatory activity both within protein-coding genes and in the regions between them. At the TAGC lab, we bring together computational biology, functional genomics and experimental collaborations to connect DNA sequence, transcription factor binding and gene expression.

Our work follows three closely connected directions: understanding exonic enhancers, investigating intergenic transcription, and building open regulatory resources through ReMap.

## Exonic enhancers: when coding DNA also regulates genes

Protein-coding exons are usually studied for the information they carry about proteins. Some of these same sequences also function as enhancers: they help control the expression of their host gene or of other genes elsewhere in the genome. These **exonic enhancers (EEs)** challenge a simple division between coding and regulatory DNA, raising the question of how a single sequence can accommodate both functions.

We identify candidate EEs by integrating transcription factor binding maps from ReMap with chromatin accessibility and other regulatory features, then test their activity through reporter assays and functional perturbations. Our [work on exonic enhancers](https://doi.org/10.1038/s41467-026-71220-6) establishes them as a widespread class of dual-function regulatory elements.

The **ANR EXONHANCER** project takes this work from discovery towards a mechanistic and evolutionary understanding. We ask when EE activity depends on cell context, how EEs influence host and distant target genes, and how their activity is shaped by three-dimensional genome organisation. We combine large-scale STARR-seq assays, CRISPR interference and comparative genomics to investigate these questions across cell types and species. A central goal is to understand how coding and regulatory constraints coexist—and how even a synonymous variant, which leaves the protein sequence unchanged, can alter regulatory activity. We also aim to make the resulting functional maps and variant evidence available as an open community resource.

The [ExonEnhancer project]({{ '/projects/exonic-enhancers/' | relative_url }}) provides links to the paper, analysis code and associated data.

## Intergenic transcription: exploring activity beyond annotated genes

Transcription extends beyond annotated genes. What does this intergenic transcription tell us about regulatory activity, cell identity and cancer? We investigate these questions by studying where RNA polymerase II binds and how transcription at those sites varies across tissues and disease states.

Our **Pol2Atlas** work brings together public RNA polymerase II ChIP-seq experiments to map more than 180,000 intergenic regions. By integrating this atlas with over 28,000 RNA-seq samples from GTEx, TCGA and ENCODE, we connected polymerase occupancy with transcriptional activity across normal and cancer tissues. The [study by de Langen and colleagues](https://doi.org/10.1016/j.xgen.2023.100411) revealed tissue-specific regulatory signatures and intergenic transcriptional markers associated with cancer types, subtypes and patient survival.

This approach extends the analysis of gene regulation beyond conventional gene expression measurements. It helps us identify active regulatory regions and formulate questions about their biological roles. To support these analyses, we also develop computational tools such as [MUFFIN](https://doi.org/10.1093/nargab/lqae051), a Python suite for analysing functional sequencing data. The [intergenic transcription project]({{ '/projects/non-coding-transcription/' | relative_url }}) brings together the publications, code and reusable datasets.

## ReMap: open resources for studying the regulatory genome

Understanding gene regulation requires reliable maps of where transcription factors and other regulatory proteins bind. Public sequencing experiments contain a wealth of this information, but differences in experimental annotation, data processing and quality make them difficult to use together. **ReMap** addresses this challenge by curating public DNA-binding experiments and analysing them through a consistent workflow to produce accessible regulatory atlases.

[ReMap 2022](https://doi.org/10.1093/nar/gkab996) provides catalogs for human, mouse, Drosophila and Arabidopsis. These resources help researchers explore which regulators bind a genomic region, examine the experimental evidence behind those binding sites, and place candidate regulatory elements in their biological context. The atlases also underpin our own research, including the identification of exonic enhancers and the integration of regulatory signals across datasets.

We treat resource development as part of our scientific work: curation, quality control, reproducible processing and clear access to the underlying data make large-scale studies useful beyond the original analysis. The [ReMap database](https://remap.univ-amu.fr/) offers downloadable catalogs and genome browser integration, while the [analysis pipeline](https://github.com/remap-cisreg/remap-pipeline) supports transparent and reproducible reuse. Our [ReMap project page]({{ '/projects/remap/' | relative_url }}) collects the publications and links to the archived resources.
