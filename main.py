from agents import Agent, Runner, trace, RunContextWrapper, function_tool
from connection import config
import asyncio
from pydantic import BaseModel
from dotenv import load_dotenv
import rich


class PassengerInfo(BaseModel):
    seat_preference: str
    travel_experience: str


User = PassengerInfo(
    seat_preference='window',
    travel_experience='first_time'
)


def dynamic_instructions(ctx: RunContextWrapper[PassengerInfo], agent: Agent):
    if ctx.context.seat_preference == 'window' and ctx.context.travel_experience == 'first_time':
        return """
        You are an airline seat preference agent. 
        Explain window benefits, mention scenic views, and reassure about flight experience.
        """

    elif ctx.context.seat_preference == 'middle' and ctx.context.travel_experience == 'frequent':
        return """
        You are an airline seat preference agent. 
        Acknowledge the compromise, suggest strategies, and offer alternatives.
        """

    elif ctx.context.seat_preference == 'any' and ctx.context.travel_experience == 'premium':
        return """
        You are an airline seat preference agent. 
        Highlight luxury options, upgrades, and priority boarding.
        """

    else:
        return """
        You are an airline seat preference agent. 
        Provide general guidance based on passenger’s seat choice and travel experience.
        """


Airline_Seat_Preference = Agent(
    name='Airline Seat Preference',
    instructions=dynamic_instructions
)


async def main():
    with trace('airline info'):
        result = await Runner.run(
            Airline_Seat_Preference,
            'tell me about flight preference.',
            run_config=config,
            context=User
        )
        rich.print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
