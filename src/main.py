
import argparse

from utils.helpers import get_response
from agents.assistant_agent import assistant_agent


def __main__():
    parser = argparse.ArgumentParser(description="Process a query for the research assistant agent.")
    parser.add_argument(
        "--query",
        type=str,
        default="Use the uploaded docs to answer 'What is Task Decomposition?'",
        help="The query to process (default: 'Use the uploaded docs to answer 'What is Task Decomposition?')"
    )
    args = parser.parse_args()
    query = args.query
    response = get_response(input_text=query, agent=assistant_agent)
    print("Response:", response)
    # print("Full Response:", full_response)

__main__()