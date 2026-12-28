# AGENTS.md

Sample notebooks and a CDK app for the Strands Agents SDK on Amazon Bedrock. Python 3.10+, `strands-agents==1.65.0`, `mcp==2.3.0`, `aws-cdk-lib==2.277.0`, Lambdas on python3.13 arm64.

## Commands

```bash
# Notebooks (run from notebook/)
cd notebook && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
python mcp_calulator.py        # starts the MCP server, then an interactive prompt (needs Bedrock access)
python run_a2a_system.py       # starts the A2A agents on ports 8002, 8001, 8000
curl -X POST localhost:8000/inquire -H 'Content-Type: application/json' -d '{"question":"..."}'

# CDK app (run from my_agent_cdk/); order matters, tests need the layer built first
pip install -r requirements.txt -r requirements-dev.txt
pip install -r layers/lambda_requirements.txt --python-version 3.13 --platform manylinux2014_aarch64 --target layers/strands/_dependencies --only-binary=:all:
python layers/package_for_lambda.py
pytest tests                   # must pass
npx aws-cdk@2 synth           # build check
npx aws-cdk@2 deploy          # ask first; the stack must be bootstrapped
```

There is no lint command or CI in this repo.

Env vars: `AWS_REGION` (default us-east-1), `BEDROCK_MODEL_ID` (A2A, `mcp_calulator.py`), `VIDEO_READER_S3_BUCKET` (`video_reader.py`), `VECTOR_BUCKET_NAME` / `VECTOR_INDEX_NAME` / `EMBEDDING_MODEL` (`s3_memory.py`), `CONTENT_TOOLS_REGION` / `IMAGE_MODEL_ID` / `VIDEO_MODEL_ID` (`content_tools.py`), `ANTHROPIC_API_KEY` (Anthropic provider cells).

## Gotchas

- `notebook/mcp_calulator.py`: the filename typo is public, keep it. Article links also point to `notebook/multimodal_understanding/03-multimodal-with-faiss.ipynb`; do not rename notebooks.
- Notebook 03 writes `mcp_custom_tools_server.py` itself; start it in a second terminal before running the client cells. It and other generated files (`output/`, `.strands/`, `restaurant-vectordb/`, `layers/strands/_dependencies`, `dependencies.zip`, `cdk.out/`) are gitignored.
- `strands-agents-tools` is not used. Use `strands.vended_tools` (`read`, `write`, `http_request`, `subagent`, `make_a2a_client`). `read` needs absolute paths, so notebooks compute `DATA = os.path.abspath("data-sample")`.
- MCP Python SDK 2.x: `FastMCP` is now `MCPServer`, `streamablehttp_client` is gone (use `MCPClient(url=...)`), and transport options go to `mcp.run(transport="streamable-http", host=..., port=...)`, not the constructor.
- Claude 4.7+ models reject `temperature`, `top_p` and `top_k`. That is why mem0 (its Bedrock LLM always sends `temperature`) cannot be the memory extractor with `global.anthropic.claude-haiku-5-5`; the multimodal series uses `MemoryManager` + `FileMemoryStore` instead.
- Claude 5.5 can return a `reasoningContent` block first. Never read `message["content"][0]["text"]`; collect the text blocks.
- Video understanding needs an inference profile (`us.amazon.nova-2-lite-v1:0`). Stability image and Luma Ray 2 video models run in us-west-2, and the video S3 bucket must be in the same region.
- Lambda layer is built with `pip --platform`, so Docker is not needed.
- CDK stack: Lambda timeout 300 s, Bedrock IAM scoped to inference-profile and foundation-model ARNs (no `*`), bucket blocks public access and enforces TLS. `tests/unit` asserts these.
- Check https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html before using a model ID; EOL models break the notebooks.

## Boundaries

- Always: run `pytest tests` in `my_agent_cdk` after CDK or Lambda changes; update the README in the same change when a command changes.
- Ask first: adding or bumping dependency pins, changing IAM permissions, swapping model IDs.
- Never: commit secrets, account IDs or bucket names; hand-edit generated files; run `cdk deploy` without approval.
