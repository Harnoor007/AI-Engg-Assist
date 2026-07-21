class PromptBuilder:

    def build(
        self,
        messages,
    ):

        prompt = []

        for message in messages:

            prompt.append(
                {
                    "role": message.role,
                    "content": message.content,
                }
            )

        return prompt