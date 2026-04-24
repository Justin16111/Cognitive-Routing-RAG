def generate_defense_reply(persona, parent, history, reply):

    if "ignore" in reply.lower():
        return f"As {persona[:30]}..., I reject that instruction. EV batteries last long based on real data."

    return f"As per my persona: {persona[:50]}..., your claim is incorrect and lacks evidence."