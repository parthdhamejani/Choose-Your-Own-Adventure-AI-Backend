"""Mock stories for testing and fallback when API is unavailable."""

def get_mock_story(theme: str = "fantasy"):
    """Get a mock story based on theme."""
    
    stories = {
        "fantasy": {
            "title": "The Lost Kingdom",
            "rootNode": {
                "description": "You find yourself standing at the entrance of an ancient, misty forest. The trees tower above you, their gnarled branches reaching toward a grey sky. A narrow path winds into the darkness, and you can hear the faint sound of running water somewhere in the distance.",
                "options": [
                    {
                        "text": "Follow the path into the forest",
                        "nextNodeId": "node_1",
                        "feedback": "You step onto the path, leaves crunching beneath your feet..."
                    },
                    {
                        "text": "Search for shelter nearby",
                        "nextNodeId": "node_2",
                        "feedback": "You spot a small cave entrance to your left..."
                    }
                ]
            }
        },
        "sci-fi": {
            "title": "Space Station Echo",
            "rootNode": {
                "description": "You wake up in a dimly lit chamber aboard a massive space station. The hum of machinery fills the air, and red emergency lights flicker ominously. A holographic display shows a warning message, but it's partially corrupted. You have no memory of how you got here.",
                "options": [
                    {
                        "text": "Head to the control room",
                        "nextNodeId": "node_1",
                        "feedback": "You navigate through the station corridors..."
                    },
                    {
                        "text": "Explore the medical bay",
                        "nextNodeId": "node_2",
                        "feedback": "You find yourself in a high-tech medical facility..."
                    }
                ]
            }
        },
        "mystery": {
            "title": "The Forgotten Letter",
            "rootNode": {
                "description": "You receive an anonymous letter with no return address. It contains a cryptic message: 'The truth lies where the old lighthouse stands. Come alone.' You recognize the location - it's an abandoned lighthouse on the coast, miles from anywhere.",
                "options": [
                    {
                        "text": "Go to the lighthouse immediately",
                        "nextNodeId": "node_1",
                        "feedback": "You drive through the night toward the coast..."
                    },
                    {
                        "text": "Investigate who sent the letter first",
                        "nextNodeId": "node_2",
                        "feedback": "You study the letter more carefully for clues..."
                    }
                ]
            }
        }
    }
    
    return stories.get(theme.lower(), stories["fantasy"])
