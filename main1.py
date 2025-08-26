from strands import Agent
from strands.models import BedrockModel
from strands_tools import calculator, current_time

# Create a Bedrock model instance
bedrock_model = BedrockModel(
    model_id="anthropic.claude-3-sonnet-20240229-v1:0", #"us.amazon.nova-premier-v1:0",
    temperature=0.3,
    top_p=0.8,
)

agent = Agent(
    model=bedrock_model,
    tools=[calculator,current_time],
)
message = """
I was born in 1997, tell me my age in years
and show the reasoning steps
"""
agent(message)