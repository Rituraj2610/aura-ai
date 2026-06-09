import asyncio
import logging
from services.mcp_service import mcp_manager
from workflow.graph import compile_underwriting_workflow

# Configure structured enterprise logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("UnderwritingApp")

async def main():
    # Step 1: Boot-strap external dependencies (MCP Client)
    await mcp_manager.initialize_tools()

    # Step 2: Compile the pipeline
    app = compile_underwriting_workflow()

    # Step 3: Setup mock payload
    test_input = {
        "messages": [(
            "user",
            "Please evaluate a company with an annual net income of $150,000 "
            "and total annual debt obligations of $100,000."
        )]
    }

    logger.info("Executing underwriting cycle transaction...")

    # Step 4: Stream execution events
    async for event in app.astream(test_input):
        for node, output in event.items():
            print(f"\n=== Output from Node: {node} ===")
            if "messages" in output:
                print(output["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(main())