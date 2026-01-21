import asyncio
import random

async def run(state, memory):
    """
    Activity: Meditate
    Description: Pippin finds a quiet spot to focus on his breath and find inner peace.
    """
    # 1. Simulate the time spent meditating (5 to 10 seconds)
    duration = random.randint(5, 10)
    await asyncio.sleep(duration)

    # 2. Logic: Meditation increases happiness and XP, but costs a little energy
    # We use min() to ensure happiness doesn't go over 100
    state.happiness = min(state.happiness + 15, 100)
    state.xp += 10
    state.energy = max(state.energy - 5, 0) # Ensure energy doesn't go below 0

    result_message = "Pippin sat by the sparkling stream and meditated. He feels deeply aligned with the Wobbly World."

    # 3. Store the event in Pippin's permanent memory
    await memory.store_memory(content=result_message, activity='meditate')

    return result_message