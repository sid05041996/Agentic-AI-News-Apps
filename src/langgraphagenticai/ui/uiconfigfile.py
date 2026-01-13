from configparser import ConfigParser  ## helps us in reading the .ini files/.,;; over heres.,;;////
##  from configparser import ConfigParser  ##

class Config:
    def __init__(self, config_file="./src/langgraphagenticai/ui/uiconfigfile.ini"):
        self.config=ConfigParser()
        self.config.read(config_file)

    def get_llmo_ptions(self):
        return self.config["DEFAULT"].get("LLM_OPTIONS").split(", ")  ## path is we are getting from the ".ini files"..!!..,,;;    

        #22#

    def get_usecase_options(self):
        return self.config["DEFAULT"].get("USECASE_OPTIONS").split(", ")

    def get_groq_model_options(self):
        return self.config["DEFAULT"].get("GROQ_MODEL_OPTIONS").split(", ")

    def get_page_title(self):
        return self.config["DEFAULT"].get("PAGE_TITLE")                    