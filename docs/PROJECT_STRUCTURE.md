# Project Structure

MIJI Research OS is organized as a full-stack industrial intelligence platform. The repository separates product code, test suites, product documentation, and development history so the project can be reviewed as an engineering portfolio without losing the implementation trail.

## Repository Overview

```text
.
├── backend/                     # FastAPI application and backend projection engines
├── frontend/                    # Next.js / React / TypeScript Research OS UI
├── tests/                       # Structured backend and source-contract test suites
├── docs/
│   ├── product/                 # Product principles and architecture notes
│   ├── development-history/     # Historical implementation plans and specs
│   └── PROJECT_STRUCTURE.md     # Repository map
├── README.md                    # GitHub and interview-oriented project overview
└── .gitignore                   # Local runtime/build artifact exclusions
```

## Backend Architecture

The backend is centered on deterministic projection engines and evidence-backed industrial intelligence.

Key areas:

- `backend/main.py` wires the FastAPI application.
- `backend/theme_intelligence/` contains the industrial intelligence domain modules.
- `backend/theme_intelligence/industrial_graph/` owns graph construction, validation, snapshots, controller metrics, opportunities, decision packets, and Scout infrastructure.
- `backend/theme_intelligence/theme_registry/` projects available themes from source systems.
- `backend/theme_intelligence/theme_ranking/` projects deterministic theme ranking and lifecycle state.
- `backend/theme_intelligence/stock_research/` projects company/entity research views.
- `backend/theme_intelligence/research_pipeline/` contains research workflow state and projections.
- `backend/.cache/` is local runtime persistence and is intentionally ignored.

Backend design principles:

- Projection layers do not replace source-of-truth systems.
- Evidence lineage remains explicit.
- Missing or unavailable evidence is not treated as favorable.
- Ranking and scoring paths are deterministic.
- Runtime caches and SQLite files are local artifacts, not portfolio source files.

## Frontend Architecture

The frontend is the Research OS presentation layer.

Protected product areas:

- `frontend/src/components/` contains workspace-level React components.
- `frontend/src/lib/` contains deterministic frontend projection helpers and contract tests.
- `frontend/src/modules/` contains terminal module definitions and workspace navigation metadata.
- `frontend/src/services/` contains API clients and response normalization.

Primary workspaces:

- Rotation: signal and capital-flow command center.
- Scout: research-candidate radar.
- Theme: industrial theme memo.
- Supply Chain: bottleneck and dependency map.
- Stock Research: company/entity research memo.

Frontend design principles:

- Each workspace answers one research question.
- UI projections do not create backend evidence.
- Theme selection and context preservation are shared across workspaces.
- Browser validation is used for workflow-level checks.

## Testing Architecture

Root-level test files have been reorganized into domain suites:

```text
tests/
├── theme_intelligence/
├── theme_scout/
├── decision_intelligence/
├── research_pipeline/
├── industrial_graph/
├── supply_chain/
├── portfolio/
├── rotation/
├── stock_research/
└── integration/
```

`tests/conftest.py` preserves repository-root and backend import compatibility for the relocated tests.

Run backend/domain validation with:

```bash
python -m pytest tests
```

Frontend validation remains under the frontend package:

```bash
cd frontend
npm test
npm run build
```

## Documentation Architecture

Product documentation:

- `docs/product/AGENTS.md`
- `docs/product/MIJI_PRODUCT.md`
- `docs/product/SERENITY.md`

Development history:

- `docs/development-history/plans/`
- `docs/development-history/specs/`

The development-history directory preserves chronological design and implementation records without keeping active planning files in the top-level product documentation path.

## Future Roadmap Summary

Portfolio-oriented future work should stay aligned with the AI-assisted industrial intelligence positioning:

- Replace demo market signals with manufacturing signals such as MES, SPC, metrology, equipment events, or yield data.
- Extend graph entities toward manufacturing-specific process steps, chambers, recipes, tools, materials, and suppliers.
- Add reviewed evidence pipelines for engineering reports, maintenance logs, process excursions, and supplier quality records.
- Build role-specific research workspaces for process, equipment, manufacturing data, and operations teams.
- Keep source-of-truth boundaries, validation gates, and evidence lineage explicit.

