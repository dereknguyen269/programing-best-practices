# Programming Best Practices

A curated engineering reference for beginners, experienced developers and AI coding agents. Find official guidance, practical examples and code-review resources without searching dozens of tabs.

[Search the website](https://dereknguyen269.github.io/programing-best-practices/) · [Beginner learning paths](docs/learning-paths.md) · [Code-review checklist](skills/best-practices/references/review-checklist.md) · [Contributing](contributing.md)

## Quick start

No setup is necessary to browse the catalog. For local search, clone the repository and use Python 3.10+:

```sh
git clone https://github.com/dereknguyen269/programing-best-practices.git
cd programing-best-practices
python3 skills/best-practices/scripts/search.py "python style guide" --recommend
python3 skills/best-practices/scripts/search.py "rust async" --lang Rust --json
```

## Use with coding agents

The versioned index ships with the repository. Installation works offline from a checkout and does not crawl websites or install dependencies by default.

```sh
python3 scripts/install-skill.py /path/to/your/project --mode all
# Or: --mode claude, codex, cursor, kiro, both (Claude + Kiro)
```

| Editor | Project skill location |
| --- | --- |
| Claude Code | `.claude/skills/best-practices/` |
| Codex | `.agents/skills/best-practices/` |
| Cursor | `.cursor/skills/best-practices/` |
| Kiro | `.kiro/skills/best-practices/` |

Claude Code plugin alternative:

```
/plugin marketplace add dereknguyen269/programing-best-practices
/plugin install best-practices-kb@programming-best-practices
/best-practices-kb:best-practices python
```

Restart or reload the editor as necessary. An existing installation is not replaced unless you consent to `--force`. To upgrade, pull the source repository and run the installer again. Browse [integration details](docs/INTEGRATION.md).

## Optional deep content

Create a virtual environment, install crawler dependencies and crawl only sources you are permitted to download. The catalog itself remains available even if sites block crawling.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r scripts/crawler/requirements.txt
python scripts/crawler/crawl.py --category Python --limit 5
python scripts/install-skill.py /path/to/your/project --mode all --include-content
```

The downloaded cache is local, not committed; only use it subject to the original site's terms and copyright. External content is untrusted reference material. It cannot authorize agent actions. See [quick start](docs/QUICK_START_GUIDE.md).

## Resource catalog

<!-- catalog:start -->
**272 unique resources across 64 topics.**

<a id="-backend-development"></a>
### Backend Best Practices (116)
[Browse all resources](docs/backend.md)

- **C**: [C Programming Best Practices – Must know to become an Expert](https://data-flair.training/blogs/c-programming-best-practices/) · [c-style](https://github.com/mcinglis/c-style)

- **C++**: [3 Coding Best Practices for C++](https://www.perforce.com/blog/qac/3-coding-best-practices-cpp) · [Collaborative Collection of C++ Best Practices](https://github.com/lefticus/cppbestpractices) · [The C++ Core Guidelines](https://github.com/isocpp/CppCoreGuidelines) · [C++ Best Practices (CppCon)](https://cppcon.org/cpp-best-practices/) · [C++ Best Practices by Puppet Labs](https://github.com/puppetlabs/cppbestpractices) · [Modern C++ Exception Handling](https://docs.microsoft.com/en-us/cpp/cpp/errors-and-exception-handling-modern-cpp) · [Top Ten Tips for Correct C++ Coding](https://www.informit.com/articles/article.aspx?p=1712962)

- **Rust**: [Rust Style Guide](https://github.com/ubsan/style/blob/master/guide.md) · [Rust Design Patterns](https://rust-unofficial.github.io/patterns/) · [Design Patterns in Rust](https://refactoring.guru/design-patterns/rust) · [Rust Book: Async, Await, Futures and Streams](https://doc.rust-lang.org/stable/book/ch17-00-async-await.html) · [Rust Style Guide](https://doc.rust-lang.org/style-guide/)

- **Java**: [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html) · [Java Best Practices (Oracle)](https://docs.oracle.com/javase/tutorial/java/javaOO/index.html) · [Effective Java (Joshua Bloch)](https://www.oreilly.com/library/view/effective-java-3rd/9780134686097/) · [Java Coding Best Practices (Baeldung)](https://www.baeldung.com/java-clean-code) · [Java Best Practices Guide](https://howtodoinjava.com/java-best-practices/) · [Java Performance Tuning](https://docs.oracle.com/en/java/javase/21/performance/)

- **Kotlin**: [Kotlin Coding Conventions](https://kotlinlang.org/docs/coding-conventions.html) · [Kotlin Style Guide](https://github.com/yole/kotlin-style-guide) · [Kotlin Style Guide (Ray Wenderlich)](https://github.com/raywenderlich/kotlin-style-guide)

- **Scala**: [Scala Best Practices](https://github.com/alexandru/scala-best-practices) · [Databricks Scala Guide](https://github.com/databricks/scala-style-guide)

- **C#**: [C# Coding Best Practices – Conventions with Examples](https://www.freecodecamp.org/news/coding-best-practices-in-c-sharp/) · [22 C# Best Practices](https://code-maze.com/csharp-22-best-practices/)

- **Node.js**: [Node.js Best Practices](https://github.com/goldbergyoni/nodebestpractices) · [Node.js Security Best Practices](https://nodejs.org/en/learn/getting-started/security-best-practices) · [Node.js Style Guide (Airbnb fork)](https://github.com/airbnb/javascript) · [Node.js Performance Best Practices](https://nodejs.org/en/learn/getting-started/introduction-to-nodejs) · [Express.js Best Practices (Official)](https://expressjs.com/en/advanced/best-practice-performance.html) · [RisingStack Node.js Style Guide](https://github.com/RisingStack/node-style-guide)

- **Python**: [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/) · [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html) · [Effective Python (Brett Slatkin)](https://effectivepython.com/) · [Best of the Best Practices (BOBP) Guide](https://gist.github.com/sloria/7001839) · [The Hitchhiker's Guide to Python](https://docs.python-guide.org/) · [Design Patterns in Python](https://refactoring.guru/design-patterns/python) · [Python Best Practices (Toptal)](https://www.toptal.com/python/tips-and-practices) · [Python Anti-Patterns](https://docs.quantifiedcode.com/python-anti-patterns/)

- **Ruby**: [Ruby Style Guide](https://github.com/airbnb/ruby) · [Ruby Tricks & Best Practices](https://github.com/franzejr/best-ruby) · [Best Practice Patterns in Ruby](https://github.com/avdi/sbpprb) · [Ruby Best Practices (Gregory Brown)](https://github.com/practicingruby/rbp-book) · [The Ruby Style Guide](https://github.com/bbatsov/ruby-style-guide) · [Shopify Ruby Style Guide](https://github.com/Shopify/ruby-style-guide) · [53 Ruby on Rails Interview Questions](https://medium.com/ruby-daily/53-ruby-on-rails-interview-questions-and-answers-eb99eed1aeb7) · [Ruby Best Practices (Toptal)](https://www.toptal.com/ruby/tips-and-practices) · [Ruby Best Practices for Beginners](https://deepsource.io/blog/ruby-dev-best-practices-for-beginners/) · [Ruby Timeouts Guide](https://github.com/ankane/the-ultimate-guide-to-ruby-timeouts) · [Design Patterns in Ruby](https://refactoring.guru/design-patterns/ruby) · [Best Practices for Writing Ruby](https://reintech.io/blog/best-practices-for-writing-ruby) · [6 Ruby Best Practices for Beginners](https://www.codementor.io/ruby-on-rails/tutorial/6-ruby-best-practices-beginners-should-know)

- **Rails**: [Rails Style Guide](https://github.com/bbatsov/rails-style-guide) · [rails_best_practices](https://github.com/flyerhzm/rails_best_practices) · [RSpec Style Guide](https://github.com/reachlocal/rspec-style-guide) · [RSpec Best Practices](https://web.archive.org/web/2024/https://github.com/abinoda/rspec-best-practices) · [Rails Database Best Practices](https://web.archive.org/web/2024/https://blog.carbonfive.com/rails-database-best-practices/) · [Active Record Query Optimization Tips](https://medium.com/@User3141592/active-record-query-performance-tips-a3c3947b968) · [ActiveRecord SQL Query Optimization](https://phrase.com/blog/posts/activerecord-speed-up-your-sql-queries/) · [Arel Cheatsheet](https://devhints.io/arel) · [Production Rails](https://github.com/ankane/production_rails) · [Securing Sensitive Data in Rails](https://ankane.org/sensitive-data-rails) · [Toptal Rails Best Practices](https://www.toptal.com/ruby-on-rails/tips-and-practices)

- **PHP**: [PHP: The Right Way](https://github.com/codeguy/php-the-right-way) · [PHP Knowledge](https://github.com/php-earth/php-knowledge) · [PHP Coding Standards](https://github.com/maxdmyers/php-style-guide)

- **Laravel**: [Laravel: The Right Way](https://github.com/laraveltherightway/laraveltherightway.github.io) · [Laravel Best Practices](https://github.com/uonick/laravel-best-practices)

- **NestJS**: [Best NestJS Practices and Advanced Techniques](https://dev.to/drbenzene/best-nestjs-practices-and-advanced-techniques-9m0) · [NestJS Official Documentation](https://docs.nestjs.com/)

- **GraphQL**: [GraphQL Best Practices (Official)](https://graphql.org/learn/best-practices/) · [Production Ready GraphQL](https://book.productionreadygraphql.com/) · [GraphQL Security Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html) · [Awesome GraphQL](https://github.com/chentsulin/awesome-graphql)

- **tRPC**: [tRPC Best Practices (Official)](https://trpc.io/docs/server/routers) · [tRPC React Query Integration](https://trpc.io/docs/client/react) · [tRPC Security Best Practices](https://trpc.io/docs/server/merging-routers)

- **Deno**: [Deno Best Practices (Official)](https://docs.deno.com/) · [Deno Standard Library](https://jsr.io/@std) · [Deno Security & Permissions](https://docs.deno.com/runtime/fundamentals/security/)

- **Bun**: [Bun Best Practices (Official)](https://bun.sh/docs) · [Bun Runtime Guide](https://bun.sh/docs/runtime) · [Bun Test Runner](https://bun.sh/docs/cli/test)

- **Elixir**: [The Elixir Style Guide](https://github.com/christopheradams/elixir_style_guide) · [Elixir Style Guide](https://github.com/lexmag/elixir-style-guide) · [Credo's Elixir Style Guide](https://github.com/rrrene/elixir-style-guide) · [10 Killer Elixir Tips #1](https://medium.com/blackode/10-killer-elixir-tips-2a9be1bec9be) · [10 Killer Elixir Tips #2](https://medium.com/blackode/10-killer-elixir-tips-2-c5f87f8a70c8) · [10 Killer Elixir Tips #3](https://medium.com/blackode/10-killer-elixir-tips-3-5c196eaec376) · [Elixir Cheatsheet](https://devhints.io/elixir) · [Elixir Metaprogramming Cheatsheet](https://devhints.io/elixir-metaprogramming)

- **Go (Golang)**: [Uber Go Style Guide](https://github.com/uber-go/guide/blob/master/style.md) · [Go Best Practices](https://github.com/mehrdadrad/GoBestPractices) · [Go Style Guide](https://github.com/AgtLucas/go-style-guide) · [Golang Tutorial Series](https://golangbot.com/learn-golang-series/) · [Go Cheat Sheet](https://github.com/a8m/golang-cheat-sheet) · [Soham Kamani – Golang](https://www.sohamkamani.com/golang/) · [Design Patterns in Go](https://refactoring.guru/design-patterns/go)

- **Swift**: [Swift Style Guide (Eure)](https://github.com/eure/swift-style-guide) · [Design Patterns in Swift](https://github.com/ochococo/Design-Patterns-In-Swift) · [Swift Style Guide (Ray Wenderlich)](https://github.com/raywenderlich/swift-style-guide)

- **Objective-C**: [NYTimes Objective-C Style Guide](https://github.com/NYTimes/objective-c-style-guide) · [Objective-C Style Guide (Ray Wenderlich)](https://github.com/raywenderlich/objective-c-style-guide) · [GitHub Objective-C Style Guide](https://github.com/github/objective-c-style-guide) · [Code Style & Best Practices for Objective-C](https://github.com/wangshengjia/-Code-Style---Best-Practise-for-Objective-C)

- **Perl**: [Effective Perl Programming: Idiomatic Perl](https://www.effectiveperlprogramming.com/) · [Perl Style Guide](https://perldoc.perl.org/perlstyle)

- **Lua**: [Lua Best Practices (Lua.org)](https://www.lua.org/gems/sample.pdf) · [Lua Style Guide](http://lua-users.org/wiki/LuaStyleGuide)

- **R**: [Beyond Basic R – Introduction & Best Practices](https://waterdata.usgs.gov/blog/intro-best-practices/) · [R Code – Best Practices](https://www.r-bloggers.com/r-code-best-practices/) · [Best Practices for Writing R Code](https://swcarpentry.github.io/r-novice-inflammation/06-best-practices-R.html) · [R Coding Style Best Practices](https://www.datanovia.com/en/blog/r-coding-style-best-practices/) · [Good Practices in R Programming (ETH Zürich)](https://stat.ethz.ch/Teaching/maechler/R/useR_2014/Maechler-2014-pr.pdf)

<a id="-frontend-development"></a>
### Frontend Best Practices (53)
[Browse all resources](docs/frontend.md)

- **HTML**: [HTML Best Practices](https://github.com/hail2u/html-best-practices) · [HTML5 (and Some CSS) Best Practice](https://web.archive.org/web/2024/https://www.codeproject.com/Tips/666578/HTML-and-Some-CSS-Best-Practice) · [Frontend Guidelines](https://github.com/bendc/frontend-guidelines) · [Google HTML Style Guide](https://google.github.io/styleguide/htmlcssguide.html#HTML)

- **CSS**: [Airbnb CSS / Sass Styleguide](https://github.com/airbnb/css) · [Dropbox (S)CSS Style Guide](https://github.com/dropbox/css-style-guide) · [CSS Coding Standards & Best Practices](https://github.com/stevekwan/best-practices/blob/master/css/best-practices.md) · [Google CSS Style Guide](https://google.github.io/styleguide/htmlcssguide.html#CSS)

- **SASS**: [Sass Coding Guidelines](https://github.com/bigcommerce/sass-style-guide) · [Sass-Guidelines](https://github.com/blackfalcon/Sass-Guidlines/blob/master/SASS-Guidelines.md) · [Sass-lang Style Rules](https://sass-lang.com/documentation/style-rules)

- **JavaScript**: [ES6 Cheatsheet](https://github.com/DrkSephy/es6-cheatsheet) · [Common JavaScript "Gotchas"](https://github.com/stevekwan/best-practices/blob/master/javascript/gotchas.md) · [Pragmatic JavaScript Standards](https://github.com/stevekwan/best-practices/blob/master/javascript/best-practices.md) · [JavaScript 规范](https://github.com/adamlu/javascript-style-guide) · [Google JavaScript Style Guide](https://google.github.io/styleguide/jsguide.html) · [JavaScript The Right Way](https://github.com/braziljs/js-the-right-way) · [MDN JavaScript Guidelines](https://developer.mozilla.org/en-US/docs/MDN/Guidelines/Code_guidelines/JavaScript) · [W3C JavaScript Best Practices](https://www.w3.org/wiki/JavaScript_best_practices) · [Clean Code JavaScript](https://github.com/ryanmcdermott/clean-code-javascript)

- **TypeScript**: [TypeScript Best Practices](https://github.com/BestCoderDotInfo/TypeScript-best-practices) · [TypeScript Do's and Don'ts](https://www.typescriptlang.org/docs/handbook/declaration-files/do-s-and-don-ts.html) · [Clean Code TypeScript](https://github.com/labs42io/clean-code-typescript) · [TypeScript Style Guide (Google)](https://google.github.io/styleguide/tsguide.html)

- **ReactJS**: [Advanced ReactJS Patterns](https://github.com/kentcdodds/advanced-react-patterns-v2) · [React Interview Questions & Answers](https://github.com/sudheerj/reactjs-interview-questions) · [React Best Practices (Airbnb)](https://github.com/airbnb/javascript/tree/master/react) · [React Patterns](https://reactpatterns.com/) · [React TypeScript Cheatsheet](https://github.com/typescript-cheatsheets/react) · [Bulletproof React](https://github.com/alan2207/bulletproof-react)

- **React Native**: [React Native Guide](https://github.com/reactnativecn/react-native-guide)

- **Vue**: [Vue.js Style Guide (Official)](https://vuejs.org/style-guide/) · [Vue 3 Best Practices (Official)](https://vuejs.org/guide/best-practices/performance.html) · [Vue 3 Composition API Guide](https://vuejs.org/guide/extras/composition-api-faq) · [Vue.js Best Practices](https://learnvue.co/articles/vue-best-practices) · [10 Good Practices for Large Vue.js Projects](https://www.telerik.com/blogs/10-good-practices-building-maintaining-large-vuejs-projects) · [Vue Best Practices (Awesome Vue)](https://github.com/vuejs/awesome-vue)

- **Angular**: [Angular Style Guide (Official)](https://angular.dev/style-guide) · [Angular Coding Style Guide](https://angular.dev/guide/styleguide) · [Angular Best Practices for Enterprise Apps](https://www.angulararchitects.io/en/blog/) · [Angular Performance Checklist](https://github.com/mgechev/angular-performance-checklist)

- **Next.js**: [Best Practices for Clean React/Next.js Projects](https://blogs.perficient.com/2023/04/25/best-practices-for-building-and-sustaining-a-clean-react-next-js-project/) · [10 Tips for Optimal Next.js Performance](https://www.fronttribe.com/stories/next-js-best-practices-10-tips-for-optimal-performance) · [Best Practices to Increase Next.js Speed](https://stackoverflow.blog/2022/12/20/best-practices-to-increase-the-speed-for-next-js-apps/)

- **Nuxt**: [Nuxt Style Guide (Official)](https://nuxt.com/docs) · [10 Nuxt Best Practices](https://climbtheladder.com/10-nuxt-best-practices/) · [Nuxt Best Practices & Tutorials](https://masteringnuxt.com/blog)

- **Svelte**: [Svelte Best Practices (Official)](https://svelte.dev/docs) · [Svelte Style Guide](https://svelte.dev/docs/svelte/typescript)

- **Solid.js**: [Solid.js Best Practices (Official)](https://docs.solidjs.com/)

- **Frontend Performance**: [Frontend Performance Best Practices (Roadmap.sh)](https://roadmap.sh/best-practices/frontend-performance) · [Web Vitals Best Practices (Google)](https://web.dev/vitals/) · [High Performance Web Apps (MDN)](https://developer.mozilla.org/en-US/docs/Learn/Performance)

<a id="️-database--data"></a>
### Database & Data Best Practices (21)
[Browse all resources](docs/database.md)

- **SQL**: [SQL Style Guide](https://www.sqlstyle.guide) · [Best Practices for Writing SQL Queries](https://www.metabase.com/learn/sql-questions/sql-best-practices) · [SQL Performance Explained (Markus Winand)](https://use-the-index-luke.com/) · [GitLab SQL Style Guide](https://about.gitlab.com/handbook/business-technology/data-team/platform/sql-style-guide/)

- **PostgreSQL**: [PostgreSQL Performance Best Practices](https://www.adservio.fr/post/postgresql-performance-best-practices) · [Best Practices for PostgreSQL Database](https://www.e2enetworks.com/blog/best-practices-for-postgresql-database) · [Run ANALYZE, Run ANALYZE, Run ANALYZE](https://ottertune.com/blog/run-postgresql-analyze-to-fix-a-slowdow-in-db/) · [Best Practices for Designing PostgreSQL Databases](https://appmaster.io/blog/best-practices-for-designing-postgresql-databases)

- **MySQL**: [MySQL Performance Best Practices](https://dev.mysql.com/doc/refman/8.0/en/optimization.html) · [MySQL Security Best Practices](https://dev.mysql.com/doc/refman/8.0/en/security-guidelines.html)

- **NoSQL**: [10 NoSQL Data Modeling Best Practices](https://climbtheladder.com/10-nosql-data-modeling-best-practices/) · [MongoDB Schema Design Best Practices](https://www.mongodb.com/developer/products/mongodb/mongodb-schema-design-best-practices/) · [11 MongoDB Security Features & Best Practices](https://satoricyber.com/mongodb-security/11-mongodb-security-features-and-best-practices/)

- **Prisma**: [Prisma Best Practices (Official)](https://www.prisma.io/docs/orm/prisma-client/queries/crud) · [Prisma Data Modeling Guide](https://www.prisma.io/docs/orm/prisma-schema/data-model) · [Prisma Performance Optimization](https://www.prisma.io/docs/orm/prisma-client/queries/query-optimization-performance) · [Prisma Security Best Practices](https://www.prisma.io/docs/orm/prisma-client/deployment)

- **Drizzle ORM**: [Drizzle ORM Best Practices (Official)](https://orm.drizzle.team/docs/guides) · [Drizzle Schema Design](https://orm.drizzle.team/docs/sql-schema-declaration) · [Drizzle Relations & Joins](https://orm.drizzle.team/docs/rqb) · [Drizzle Production Deployment](https://orm.drizzle.team/docs/migrations)

<a id="-mobile-development"></a>
### Mobile Development Best Practices (6)
[Browse all resources](docs/mobile.md)

- **Flutter**: [Performance Best Practices](https://flutter.dev/docs/perf/rendering/best-practices) · [Flutter: Best Practices and Tips](https://medium.com/flutter-community/flutter-best-practices-and-tips-7c2782c9ebb5) · [Flutter Development Best Practices](https://heartbeat.fritz.ai/flutter-development-best-practices-3e162765340a)

- **Dart**: [Dart & Flutter Best Practices](https://lazebny.io/flutter-best-practices/) · [Performance Best Practices](https://docs.flutter.dev/perf/best-practices) · [Writing Clean Code in Dart: Best Practices & Design Patterns](https://clouddevs.com/dart/clean-code/)

<a id="️-devops--infrastructure"></a>
### DevOps & Infrastructure Best Practices (22)
[Browse all resources](docs/devops.md)

- **AWS**: [AWS Best Practices (Roadmap.sh)](https://roadmap.sh/best-practices/aws) · [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/)

- **Microservices & Cloud-Native**: [12 Factors for Building Cloud-Native Apps](https://12factor.net/) · [Microservices Best Practices (Microsoft)](https://learn.microsoft.com/en-us/azure/architecture/microservices/) · [Microservices Patterns (Chris Richardson)](https://microservices.io/patterns/index.html) · [Cloud-Native Patterns (CNCF)](https://github.com/cncf/presentations)

- **Docker**: [Docker Best Practices (Official)](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/) · [Docker Security Best Practices](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html) · [Docker & Kubernetes Best Practices (Google)](https://cloud.google.com/architecture/best-practices-for-building-containers) · [Awesome Docker](https://github.com/veggiemonk/awesome-docker)

- **Kubernetes**: [Kubernetes Best Practices (Google)](https://cloud.google.com/blog/products/containers-kubernetes/your-guide-kubernetes-best-practices) · [Kubernetes Production Best Practices](https://learnk8s.io/production-best-practices) · [Kubernetes Security Best Practices](https://kubernetes.io/docs/concepts/security/security-checklist/) · [Awesome Kubernetes](https://github.com/ramitsurana/awesome-kubernetes)

- **API Security**: [API Security Best Practices (Roadmap.sh)](https://roadmap.sh/best-practices/api-security) · [API Security Checklist](https://github.com/shieldfy/API-Security-Checklist) · [OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0x00-header/) · [JWT Best Practices (Auth0)](https://auth0.com/blog/ten-things-you-should-know-about-tokens-and-cookies/) · [REST API Security Best Practices (Microsoft)](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)

- **DevSecOps & Security**: [OWASP Top 10 (2024)](https://owasp.org/www-project-top-ten/) · [Zero Trust Security Model](https://www.microsoft.com/security/blog/zero-trust/) · [Best Practices for Secure CI/CD](https://snyk.io/learn/devsecops/)

<a id="-ai--data-science"></a>
### AI & Data Science Best Practices (20)
[Browse all resources](docs/ai-ml.md)

- **AI/ML Engineering**: [MLOps Best Practices (Google Cloud)](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning) · [Responsible AI Practices (Google)](https://ai.google/responsibilities/responsible-ai-practices/) · [Anthropic Prompt Engineering Guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) · [OpenAI Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering) · [LLM Application Best Practices (Anthropic)](https://docs.anthropic.com/en/docs/build-with-claude) · [IBM Data Science – Best Practices](https://github.com/IBM/data-science-best-practices) · [ETL Best Practices with Airflow](https://github.com/gtoonstra/etl-with-airflow) · [dbt Best Practices Guide](https://docs.getdbt.com/guides/best-practices) · [Evaluation for LLM Apps (LangSmith)](https://docs.smith.langchain.com/evaluation) · [LLM Security (OWASP Top 10 for LLM)](https://genai.owasp.org/) · [Effective AI Pair Programming (GitHub Copilot)](https://github.com/features/copilot) · [Cursor AI Best Practices](https://docs.cursor.com/get-started/best-practices) · [Claude Code Best Practices](https://docs.anthropic.com/en/docs/claude-code) · [DevOps with AI Agents](https://docs.anthropic.com/en/docs/agents-and-tools) · [Awesome AI Tools](https://github.com/mahseema/awesome-ai-tools) · [Best Practices for Coding with AI](https://blog.codacy.com/best-practices-for-coding-with-ai) · [The Do's and Don'ts of Using AI in Software Development](https://www.kodeco.com/41989083-the-do-s-and-don-ts-of-using-ai-in-software-development) · [10 Best Practices for Secure AI Development](https://snyk.io/blog/10-best-practices-for-securely-developing-with-ai/) · [Exploring Generative AI](https://martinfowler.com/articles/exploring-gen-ai.html) · [AI Coding Guidelines (Google)](https://google.github.io/styleguide/)

<a id="️-development-tools--practices"></a>
### Development Tools & Practices (34)
[Browse all resources](docs/tools.md)

- **Code Review**: [Code Review Best Practices (Roadmap.sh)](https://roadmap.sh/best-practices/code-review) · [Google Code Review Developer Guide](https://google.github.io/eng-practices/review/) · [Code Review Best Practices (Palantir)](https://github.com/palantir/gradle-baseline/blob/develop/docs/best-practices/code-reviews/readme.md)

- **Git**: [Git Best Practices (Seth Robertson)](https://sethrobertson.github.io/GitBestPractices/) · [Conventional Commits](https://www.conventionalcommits.org/) · [Git Flow](https://nvie.com/posts/a-successful-git-branching-model/) · [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow) · [Trunk Based Development](https://trunkbaseddevelopment.com/)

- **Team & Collaboration**: [Remote Engineering Best Practices](https://about.gitlab.com/company/culture/all-remote/) · [Agile Development Best Practices](https://www.atlassian.com/agile) · [Effective Pair Programming](https://martinfowler.com/articles/on-pair-programming.html)

- **Bash Script**: [Bash Best Practices](https://bertvv.github.io/cheat-sheets/Bash.html) · [progrium/bashstyle](https://github.com/progrium/bashstyle) · [Best Practices for Bash Scripts](https://hyperskill.org/learn/step/19230) · [Shell Style Guide (Google)](https://google.github.io/styleguide/shellguide.html)

- **Biome**: [Biome Getting Started](https://biomejs.dev/guides/getting-started/) · [Biome Configuration Guide](https://biomejs.dev/reference/configuration/) · [Biome Linter Rules](https://biomejs.dev/linter/) · [Biome vs ESLint/Prettier Migration](https://biomejs.dev/guides/migrate-eslint-prettier/)

- **Turborepo**: [Turborepo Getting Started](https://turbo.build/repo/docs) · [Turborepo Configuration Guide](https://turbo.build/repo/docs/reference/configuration) · [Turborepo Remote Caching](https://turbo.build/repo/docs/core-concepts/remote-caching) · [Migrating to Turborepo](https://turborepo.com/docs/guides/migrating-from-nx)

- **Nx**: [Nx Getting Started](https://nx.dev/getting-started/intro) · [Nx Best Practices Guide](https://nx.dev/recipes/enforce-module-boundaries) · [Nx Monorepo Patterns](https://nx.dev/concepts/decisions/overview) · [Nx vs Turborepo Trade-offs](https://nx.dev/docs/kb/nx-vs-turborepo)

- **General Testing**: [JavaScript Testing Best Practices](https://github.com/goldbergyoni/javascript-testing-best-practices) · [Unit Testing Best Practices (Microsoft)](https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices) · [The Art of Unit Testing](https://www.artofunittesting.com/) · [Testing Best Practices (Martin Fowler)](https://martinfowler.com/testing/) · [Test-Driven Development (TDD) Guide](https://testdriven.io/test-driven-development/)

- **System Design**: [System Design 101](https://github.com/ByteByteGoHq/system-design-101#system-design-101)

- **Performance & Scalability**: [Scaling Applications (Netflix Tech Blog)](https://netflixtechblog.com/)

<!-- catalog:end -->

## Maintain the catalog

Edit `data/resources.csv` as the single source of truth and run:

```sh
python3 scripts/generate_catalog.py
python3 -m unittest discover -s tests -v
python3 scripts/validate_links.py
```

The generator updates this section, category pages, the web catalog and both bundled search indexes. The catalog version and SHA-256 identify the exact metadata snapshot. Unknown license, version, difficulty or last-verified values are intentionally left unknown/blank; a working URL does not prove the article's advice is current. Weekly GitHub Actions check links and propose known replacements.

## License

Repository-authored material is released under [The Unlicense](LICENSE). Linked articles retain their own licenses. The bundled index contains bibliographic metadata, not scraped third-party article text.
