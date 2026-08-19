import random

def generate_product():

    product_status = random.choice(
        ["GOOD", "GOOD", "GOOD", "DEFECT"]
    )

    confidence = random.randint(85, 99)

    return {

        "position": 0,

        "status": product_status,

        "confidence": confidence,

        "rejected": False
    }