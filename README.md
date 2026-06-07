<div align="center">
  <a href="https://flyskypie.github.io/tiddlyrag-planning/">
    <img src="docs/logo.svg" alt="TiddlyRAG" width="300" height="auto" />
  </a>
  <p align="center">
    <b>POC: MWS Survey</b>
  </p>
</div>

> [!WARNING]
> This POC is aborted.

## What's TiddlyRAG?

Please check [the planning repo](https://github.com/FlySkyPie/tiddlyrag-planning).

## Original Plan

MWS (MultiWikiServer) is TiddlyWiki's official multiple-tenant backend server, but it's not micro-service friendly. So I thought extract HTP API in re-implement in modren way such as NestJS is good idea.

## Why It's Aborted

I noticed there is Recipe-Bag model in MWS, and I wonder where is model come from? What's expected behavior?

So I start my investigation on MWS's GitHub Issues, and here is what I found:

- Most of discussion is stick around ACL issue. But this is caused by incorrect ACM (Access Control Model), the business model such as Recipe-Bag should uing ReBAC (Relationship-based access control) instead of ACL.
- Second most topic is UI of Admin dashboard, but meanwhile the project still can't provide solid micro-service.
- [Major developer don't see Docker as a thing](https://github.com/TiddlyWiki/MultiWikiServer/issues/122#issuecomment-3702946673), lack of modern DevOps mind.
- [Some discussion involved backend render stuff (hybrid pattern)](https://github.com/TiddlyWiki/MultiWikiServer/pull/5#issuecomment-2691601338), they trying re-invent Next.js bascily.

So I abandoned this path, and re-direct to TiddlyWeb, MWS's API is more complex compared to TiddlyWeb, due to extra ACL and RPC stuff.
