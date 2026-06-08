<div align="center">
  <a href="https://flyskypie.github.io/tiddlyrag-planning/">
    <img src="docs/logo.svg" alt="TiddlyRAG" width="300" height="auto" />
  </a>
  <p align="center">
    <b>POC: TiddlyWeb Survey</b>
  </p>
</div>

> [!WARNING]
> This POC is aborted.

## What's TiddlyRAG?

Please check [the planning repo](https://github.com/FlySkyPie/tiddlyrag-planning).

## Usage

```shell
pdm install

pdm run test
```

## Original Plan

TiddlyRAG required a microservise used to storing TiddlyWiki data. Compare to MWS (MultiWikiServer), TiddlyWeb have more solid implementation, so it should be a good start point.

But TiddlyWeb still stock in Python 2.7/3.3 era, and containing some legacy design (WSGI, weak typing pattern...), so it's hard to integrate into modern toolchain directly.

The plan is 2 stages:

1. Python stage
    1. Using clean architecture to migrate legacy code
        - Domain Layer: Anemic Domain Model + Protocol
        - Infrastructure Layer: Implementation of legacy code and tests.
        - Application: HTTP server with NtestJS style.
    2. Migrate Model and Protocol
    3. Migrate core implementation
    4. Migrate test cased
    5. Improvement
        - Refactoring legacy implementation to match modern style
        - Move implementation to Domain Layer, being more independent.
        - Or move implementation to Application Layer, being more match modern pattern.
2. Typescript stage
    - Migrate implementation to NestJS.
    - Back to TiddlyWiki's Node.js ecosystem.

## Why It's Aborted

TiddlyWeb implement a Filter module which operate query logic in Python would cause N+1 Query Problem.

The syntax is hard to migrate to SQL based modern storage backend, the cost to keep compatibility is high, need a customize DSL (Domain-specific language) as midelware between the filter syntax and SQL.

Current implementation separate store and query logic into:

- Overlay
- Filter
- Store

But in modern model, all of them would implement in Repository layer which directly implement by SQL logic.

The test case most are integration test, it's not possible to reused when changing the modules model.
