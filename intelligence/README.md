# EquityLens Intelligence prototype

An isolated React/Vite workspace using Palantir's open-source [Blueprint](https://github.com/palantir/blueprint) UI toolkit. It does not require a Foundry account.

## Run locally

Install Node.js 22 LTS, then from the repository root:

```sh
cd intelligence
npm install
npm run dev
```

Open the localhost URL printed by Vite. Run `npm run build` to check the production bundle.

## Scope

Three static company records (Apple, Microsoft and NVIDIA), a relationship explorer, and links to primary SEC filing indexes. The industry labels are prototype classifications. No live financial values are fabricated.

This is not yet embedded into Streamlit. Next: define a stable Python data contract using existing SEC and company datasets; add a Streamlit component bridge; test mobile layout and deploy only after review. The eventual Foundry adapter requires an enrollment, configured ontology and authentication.

Never commit access tokens or credentials. This prototype uses no API keys. Blueprint is a third-party dependency; its license and notices apply.