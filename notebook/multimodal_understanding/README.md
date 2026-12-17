# Multimodal AI with Strands Agents

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12+-blue.svg" alt="Python 3.12+">
  <img src="https://img.shields.io/badge/AWS-Bedrock-orange.svg" alt="AWS Bedrock">
  <img src="https://img.shields.io/badge/Code-10--35_lines-green.svg" alt="10-35 lines">
</p>

Build production-ready multimodal AI systems in **minutes, not hours**. Process images, documents, and videos with just a few lines of code using [Strands Agents](https://strandsagents.com/) built-in tools—no custom code required.

**Why Strands Agents?**

✅ **SDK vended tools** - `read`, `write`, `subagent` ready to use, plus small custom Bedrock tools (`video_reader`, `generate_image`, `generate_video`, `s3_vector_memory`)  
✅ **Minimal code** - Complete agents in 10-35 lines  
✅ **No boilerplate** - Focus on logic, not infrastructure  
✅ **AWS-native** - Seamless integration with Bedrock, S3, and more

---

## 🚀 Quick Start

**Prerequisites:** AWS account with [Amazon Bedrock](https://aws.amazon.com/bedrock/) access, Python 3.12+ (tested with 3.13)

```bash
# Install dependencies
pip install -r requirements.txt

# Configure AWS credentials
aws configure
```

### Code Simplicity Example

**Traditional approach:** 100+ lines of custom code for video processing

**Strands Agents approach:** 10 lines with built-in tools

```python
from strands import Agent
from strands.models import BedrockModel
from strands.vended_tools import write
from content_tools import generate_image, generate_video  # custom tools in this folder (Bedrock InvokeModel / StartAsyncInvoke)

# Create agent with built-in tools (no custom code needed!)
agent = Agent(
    model=BedrockModel(model_id="global.anthropic.claude-haiku-5-5"),
    tools=[generate_image, generate_video, write]  # Ready to use!
)

# Generate content with a simple prompt
response = agent("Generate a travel image of Paris and a 6-second video tour")
```

**That's it!** No custom video processing, no S3 upload logic, no frame extraction code. Strands provides everything.

---

## 📚 Tutorials

Six progressive tutorials from basic multimodal processing to production-ready AI systems.

| Tutorial | Notebook | Built-in Tools | Code | What You Build | Key Learning |
|----------|----------|----------------|------|----------------|--------------|
| **01** | [Image & Document Analysis](01-multimodal-basic.ipynb) | `read` (SDK vended) | ~15 lines | Multimodal content processing | Claude Haiku 5.5 multimodal input |
| **02** | [Video Analysis & MCP](02-multimodal-with-mcp.ipynb) | `video_reader`, MCP | ~20 lines | Video processing + external tools | Amazon Nova 2 Lite, MCP integration |
| **03** | [Local Long-Term Memory](03-multimodal-with-faiss.ipynb) | `MemoryManager`, `FileMemoryStore` | ~25 lines | Cross-session memory | Automatic extraction, `add_memory` / `search_memory` tools |
| **04** | [Production Memory with S3](04-multimodal-with-s3-vectors.ipynb) | `s3_vector_memory` | ~25 lines | AWS-native vector storage | S3 Vectors, user isolation |
| **05** | [AI Content Generation](05-travel-content-generator.ipynb) | `generate_image`, `generate_video`, `download_from_s3`, `write` | ~30 lines | Generate images & videos | Stability AI Stable Image Core (Legacy, [end of life 2027-05-09](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html)), Luma AI Ray 2 (async) |
| **06** | [Intelligent Travel Assistant](06-travel-assistant-demo.ipynb) | All tools combined | ~35 lines | Complete AI assistant | End-to-end multimodal system |

---

**Related Resources:**
- **Tutorial 03 Article:** [Multi-Modal Content Processing with FAISS Memory](https://dev.to/aws/multi-modal-content-processing-with-strands-agent-and-faiss-memory-39hg)
- **Tutorial 04 Docs:** [Amazon S3 Vectors Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors.html)
- **Tutorial 05 App:** `travel_content_generator.py` (standalone content generator)

## Tools & Files

| File | Purpose | Used In |
|------|---------|---------|
| `video_reader.py` | Process videos with S3 upload | Chapters 2-6 |
| `video_reader_local.py` | Process videos locally (no S3) | Chapters 2-6 |
| `s3_memory.py` | AWS-native memory with S3 Vectors | Chapters 4, 6 |
| `content_tools.py` | Image (Stability AI) and video (Luma AI Ray 2) generation tools on Amazon Bedrock | Chapter 5 |
| `travel_content_generator.py` | Standalone content generator app | Chapter 5 |
| `../requirements.txt` | Python dependencies (pinned) | All chapters |

## Skills You'll Gain

**Multimodal AI**
- Process images, documents, and videos
- Generate visual and video content
- Build cross-modal intelligence

**Memory Systems**
- Implement long-term memory (`FileMemoryStore` locally, S3 Vectors in production)
- Manage user-specific memory
- Deploy production-ready memory

**AWS Services**
- Amazon Bedrock (Claude, Nova models)
- Amazon S3 Vectors (vector storage)
- Amazon Transcribe (audio processing)

**Production Patterns**
- Stateless → Stateful → Distributed
- Local development → Cloud deployment
- Prototype → Production

## Real-World Applications

**Content Creation**
- Automated travel content generation
- Marketing material production
- Multi-format content pipelines

**Intelligent Assistants**
- Travel planning with memory
- Customer support with context
- Research assistants

**Enterprise Solutions**
- Content moderation at scale
- Document intelligence
- Knowledge management systems

## AWS Services Used

| Service | Purpose | Cost |
|---------|---------|------|
| [Amazon Bedrock](https://aws.amazon.com/bedrock/) | Model inference (Claude, Nova) | Pay per request |
| [Amazon S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors.html) | Vector storage | Pay per GB stored |
| [Amazon S3](https://aws.amazon.com/s3/) | Media file storage | Pay per GB stored |

**Cost optimization:** Use `FileMemoryStore` (Chapter 3) for development, S3 Vectors (Chapter 4) for production.

## Documentation

**Strands Agents**
- [Official Documentation](https://strandsagents.com/)
- [SDK Repository](https://github.com/strands-agents/harness-sdk)
- [Community tools migration guide](https://strandsagents.com/docs/user-guide/migrate/strands-agents-tools/)

**AWS Services**
- [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/)
- [Amazon S3 Vectors Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors.html)
- [Amazon Nova Models](https://docs.aws.amazon.com/nova/latest/userguide/)

**Articles**
- [Multi-Modal Content Processing with FAISS Memory](https://dev.to/aws/multi-modal-content-processing-with-strands-agent-and-faiss-memory-39hg)

## Best Practices

**Development Workflow**
1. Start with Chapter 1 for fundamentals
2. Add capabilities progressively
3. Test locally with `FileMemoryStore` (Chapter 3)
4. Deploy to production with S3 Vectors (Chapter 4)

**Memory Management**
- Use `user_id` for multi-user isolation
- Set similarity thresholds (0.7-0.8 recommended)
- Implement data retention policies

**Cost Control**
- Monitor Bedrock API usage
- Optimize prompt lengths
- Use appropriate model sizes

## Troubleshooting

**Common Issues**

| Issue | Solution |
|-------|----------|
| AWS credentials not found | Run `aws configure` |
| Bedrock access denied | Enable models in Bedrock console |
| Video generation fails | Verify S3 bucket exists and has permissions |
| Memory not persisting | Check the `.strands/memory/` folder is writable (FileMemoryStore) or the S3 Vectors bucket/index names |

**Need help?** Check the [Strands Agents documentation](https://strandsagents.com/) or open an issue.

---

**Ready to build?** Start with [Chapter 1: Basic Multimodal Processing](01-multimodal-basic.ipynb)

---

🇻🇪🇨🇱 **Created by** [Eli](https://www.linkedin.com/in/lizfue/) | [Dev.to](https://dev.to/elizabethfuentes12) | [GitHub](https://github.com/elizabethfuentes12/)
