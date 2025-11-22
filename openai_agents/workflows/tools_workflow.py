from __future__ import annotations

from datetime import timedelta

from temporalio.contrib import openai_agents as temporal_agents
from temporalio import workflow

with workflow.unsafe.imports_passed_through():
    from agents import Agent, Runner
    from openai_agents.workflows.get_weather_activity import get_weather_alerts
    from openai_agents.workflows.location_activities import get_ip_address, get_location_info


@workflow.defn
class ToolsWorkflow:
    @workflow.run
    async def run(self, question: str) -> str:
        agent = Agent(
            name="Hello world",
            instructions="You are a helpful agent.",
            tools=[
                temporal_agents.workflow.activity_as_tool(
                    get_weather_alerts, start_to_close_timeout=timedelta(seconds=30)
                ),
                temporal_agents.workflow.activity_as_tool(
                    get_ip_address, start_to_close_timeout=timedelta(seconds=30)
                ),
                temporal_agents.workflow.activity_as_tool(
                    get_location_info, start_to_close_timeout=timedelta(seconds=30)
                ),
            ],
        )

        result = await Runner.run(agent, input=question)
        return result.final_output
