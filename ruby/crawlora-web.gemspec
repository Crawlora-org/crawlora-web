require_relative "lib/crawlora/web/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-web"
  spec.version = Crawlora::Web::VERSION
  spec.summary = "Web Retrieval API client for Crawlora (9 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Web Retrieval API. Access web search, page scraping, URL discovery, crawl jobs and results, and technology detection. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-web", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-web/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
