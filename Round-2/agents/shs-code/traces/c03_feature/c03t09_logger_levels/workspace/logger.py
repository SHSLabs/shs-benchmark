class Logger:
    def __init__(self): self.messages=[]
    def log(self,msg): self.messages.append(msg)
    def _log(self,level,msg): self.messages.append(f"{level}: {msg}")
    def info(self,msg): self._log("INFO",msg)
    def warn(self,msg): self._log("WARN",msg)
    def error(self,msg): self._log("ERROR",msg)
    def filter(self,level):
        prefix = str(level).upper() + ": "
        return [m for m in self.messages if isinstance(m,str) and m.startswith(prefix)]
