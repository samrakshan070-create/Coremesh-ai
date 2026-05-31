from models.inference_model import BaseAIModel
import time

class ResNetModel(BaseAIModel):
    def load(self):
        return "resnet_placeholder"

    def predict(self, input_data):
        time.sleep(0.2)
        return {"class": "dog", "confidence": 0.99, "model": "resnet"}