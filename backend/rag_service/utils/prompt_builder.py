class PromptBuilder:
    @staticmethod
    def construct_context(chunks):
        if not chunks:
            return "No relevant context found."
            
        context_parts = []
        for chunk in chunks:
            part = f"Page {chunk['page']}:\n{chunk['text']}"
            context_parts.append(part)
        return "\n\n".join(context_parts)

    @staticmethod
    def build_final_prompt(question, chunks):
        context = PromptBuilder.construct_context(chunks)
        
        prompt = f"""You are an AI assistant answering questions from study notes.

Use ONLY the provided context.

If the answer cannot be found in the context, respond with:
"I could not find the answer in the notes."

Context:
{context}

Question:
{question}

Answer:"""
        return prompt

prompt_builder = PromptBuilder()
