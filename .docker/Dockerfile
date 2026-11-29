FROM ruby:3.4-bookworm
WORKDIR /usr/src/app
COPY Gemfile Gemfile.lock ./
RUN gem install bundler --version 2.5.6 && bundle _2.5.6_ install
EXPOSE 4000
CMD ["bundle", "exec", "jekyll", "serve", "--host", "0.0.0.0", "--port", "4000", "--force_polling", "--trace"]
