import pyautogui
from time import sleep

class Vision:
    def __init__(self):
        pass

    def take_screenshot(self, file_name):
        im = pyautogui.screenshot()
        im.save(file_name)
    
    def create_vision_context(self):
        context_images = []
        folder = 'screenshots/'
        for i in range(10):
            file_path = folder + f'{i}.jpg'
            self.take_screenshot(file_path)
            context_images.append(file_path)
            sleep(1)
        
        return context_images
