# Получатель (Receiver) — объект, который знает, как делать работу
class Light:
    def turn_on(self):
        print("💡 Лампа включена")
        
    def turn_off(self):
        print("🌑 Лампа выключена")

# Базовая команда
class Command:
    def execute(self):
        pass
    def undo(self):
        pass

# Конкретная команда
class LightOnCommand(Command):
    def __init__(self, light):
        self.light = light
        
    def execute(self):
        self.light.turn_on()
        
    def undo(self):
        self.light.turn_off()

# Инициатор (Invoker) — вызывает команды
class RemoteControl:
    def __init__(self):
        self.history = []
        
    def submit(self, command):
        command.execute()
        self.history.append(command) # Сохраняем для отмены
        
    def undo_last(self):
        if self.history:
            last_command = self.history.pop()
            last_command.undo()

# --- Проверяем в деле ---
bedroom_light = Light()
switch_on = LightOnCommand(bedroom_light)
remote = RemoteControl()

remote.submit(switch_on)  # Выведет: 💡 Лампа включена
remote.undo_last()       # Выведет: 🌑 Лампа выключена