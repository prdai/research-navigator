from crewai_tools import QdrantVectorSearchTool, TavilyExtractorTool, TavilySearchTool
from langsmith import traceable

from app.config import (
    qdrant_vector_search_tool_config,
    tavily_extractor_tool_config,
    tavily_search_tool_config,
)


@traceable(run_type="tool")
def get_tavily_extractor_tool() -> TavilyExtractorTool:
    return TavilyExtractorTool(**tavily_extractor_tool_config)


@traceable(run_type="tool")
def get_tavily_search_tool() -> TavilySearchTool:
    return TavilySearchTool(**tavily_search_tool_config)


@traceable(run_type="tool")
def get_qdrant_vector_search_tool() -> QdrantVectorSearchTool:
    return QdrantVectorSearchTool(qdrant_config=qdrant_vector_search_tool_config)
