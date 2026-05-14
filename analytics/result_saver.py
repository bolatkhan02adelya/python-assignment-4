import json


class ResultSaver:


    def __init__(self, result, filepath):
        self.result   = result
        self.filepath = filepath

    def save_json(self):
        try:

            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(self.result, f, indent=4, ensure_ascii=False)
            print(f"Result saved to {self.filepath}")
        except Exception as e:
            print(f"Error saving file: {e}")