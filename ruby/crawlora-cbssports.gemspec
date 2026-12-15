require_relative "lib/crawlora/cbssports/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-cbssports"
  spec.version = Crawlora::Cbssports::VERSION
  spec.summary = "CBS Sports API client for Crawlora (5 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted CBS Sports API. Access sports news, headlines, sections, articles, and authors. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-cbssports", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-cbssports/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
