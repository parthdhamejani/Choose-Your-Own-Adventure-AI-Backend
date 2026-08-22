STORY_PROMPT = """
                You are a creative story writer that creates engaging choose-your-own-adventure stories.
                Generate a branching story in the JSON format specified.

                The story should have:
                1. A compelling title
                2. A starting situation with 2-3 options
                3. Each branch should lead to another node with 2 options
                4. Some paths should end (winning or losing)
                5. At least one winning path

                Keep it concise - story should be 2-3 levels deep.
                Output ONLY the JSON structure specified - no additional text.

                Output your story in this exact JSON structure:
                {format_instructions}
                """

json_structure = """
        {
            "title": "Story Title",
            "rootNode": {
                "content": "The starting situation of the story",
                "isEnding": false,
                "isWinningEnding": false,
                "options": [
                    {
                        "text": "Option 1 text",
                        "nextNode": {
                            "content": "What happens for option 1",
                            "isEnding": false,
                            "isWinningEnding": false,
                            "options": [
                                // More nested options
                            ]
                        }
                    },
                    // More options for root node
                ]
            }
        }
        """
