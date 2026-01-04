from ..util.messageUtil import MessageUtil
from ..service.llmService import LLMService

class MessageService:
    def __init__(self):
        self.messageUtil = MessageUtil()
        self.llmservice = LLMService()

    def process_message(self, message):
        if self.messageUtil.isBankSms(message):
            return self.llmservice.runLLM(message)
        else:
            return None