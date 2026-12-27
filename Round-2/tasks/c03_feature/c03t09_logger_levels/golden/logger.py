class Logger:
    def __init__(self): self.messages=[]
    def log(self,msg): self.messages.append(msg)
    def info(self,msg): self.messages.append('INFO: '+msg)
    def warn(self,msg): self.messages.append('WARN: '+msg)
    def error(self,msg): self.messages.append('ERROR: '+msg)
    def filter(self,level):
        p=level.upper()+': '; return [x for x in self.messages if x.startswith(p)]
