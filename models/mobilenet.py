from models.inference_model import BaseAIModel
import time

class MobileNetModel(BaseAIModel):
    def load(self):
        return "mobilenet_placeholder"

    def predict(self, input_data):
        time.sleep(0.01)
        return {"class": "cat", "confidence": 0.97, "model": "mobilenet"}