import os
import json
from groq import Groq
from dotenv import load_dotenv
from todo_tools import ToDoManager
from memory_system import MemorySystem

load_dotenv()

class AIAgent:
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment")
        
        self.client = Groq(api_key=api_key)
        self.todo_manager = ToDoManager()
        self.memory_system = MemorySystem()
        
        self.model = "llama-3.3-70b-versatile"
        
        self.system_prompt = (
            "You are a helpful Voice-Based AI Assistant. You have access to tools for managing "
            "a To-Do list and storing/recalling user memories. "
            "IMPORTANT: When you need to use a tool, use the provided tool-calling functionality. "
            "Do not output raw XML tags. Respond concisely to the user."
        )
        
        self.messages = [
            {"role": "system", "content": self.system_prompt}
        ]
        
        # Tools definition in OpenAI/Groq format
        self.tools = [
            {
                "type": "function",
                "function": {
                    "name": "add_task",
                    "description": "Add a new task to the To-Do list",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "task_description": {"type": "string", "description": "The description of the task"}
                        },
                        "required": ["task_description"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "list_tasks",
                    "description": "Show all current tasks in the To-Do list",
                    "parameters": {"type": "object", "properties": {}}
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "update_task",
                    "description": "Update an existing task's description or status",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "task_id": {"type": "integer", "description": "The ID of the task"},
                            "new_description": {"type": "string", "description": "The new description (optional)"},
                            "status": {"type": "string", "enum": ["pending", "completed"], "description": "The new status (optional)"}
                        },
                        "required": ["task_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "delete_task",
                    "description": "Delete a task from the To-Do list",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "task_id": {"type": "integer", "description": "The ID of the task"}
                        },
                        "required": ["task_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "store_memory",
                    "description": "Save an important piece of information about the user",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "content": {"type": "string", "description": "The information to remember"}
                        },
                        "required": ["content"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "recall_memories",
                    "description": "Retrieve stored memories, optionally filtering by a query",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {"type": "string", "description": "The keyword to search for (optional)"}
                        }
                    }
                }
            }
        ]

    def process_input(self, text):
        if not text:
            return "I'm sorry, I didn't hear anything."
        
        self.messages.append({"role": "user", "content": text})
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.messages,
            tools=self.tools,
            tool_choice="auto"
        )
        
        response_message = response.choices[0].message
        tool_calls = response_message.tool_calls
        
        if tool_calls:
            self.messages.append(response_message)
            
            for tool_call in tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)
                
                # Execute the corresponding tool
                if function_name == "add_task":
                    result = self.todo_manager.add_task(**function_args)
                elif function_name == "list_tasks":
                    result = self.todo_manager.list_tasks()
                elif function_name == "update_task":
                    result = self.todo_manager.update_task(**function_args)
                elif function_name == "delete_task":
                    result = self.todo_manager.delete_task(**function_args)
                elif function_name == "store_memory":
                    result = self.memory_system.store_memory(**function_args)
                elif function_name == "recall_memories":
                    result = self.memory_system.recall_memories(**function_args)
                else:
                    result = "Error: Unknown tool"
                
                self.messages.append({
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": function_name,
                    "content": result,
                })
            
            # Second call to get the final response
            second_response = self.client.chat.completions.create(
                model=self.model,
                messages=self.messages
            )
            final_text = second_response.choices[0].message.content
            self.messages.append({"role": "assistant", "content": final_text})
            return final_text
        else:
            self.messages.append({"role": "assistant", "content": response_message.content})
            return response_message.content
