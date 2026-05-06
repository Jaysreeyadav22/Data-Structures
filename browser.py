class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop() 
        return "❌ Stack is empty!"

    def peek(self):
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)   

class BrowserHistory:
    def __init__(self):
        self.back_stack = Stack()  
        self.forward_stack = Stack()  
    
    def visit(self, url):
        self.back_stack.push(url)
        self.forward_stack = Stack()  

    def go_back(self):
        if self.back_stack.is_empty():
            print("❌ Nothing to go back to!")
            return
        url = self.back_stack.pop()
        self.forward_stack.push(url)
        return self.back_stack.peek() 

    def go_forward(self):
        if self.forward_stack.is_empty():
            print("❌ Nothing to go forward to!")
            return
        url = self.forward_stack.pop()
        self.back_stack.push(url)
        return url

    def current_page(self):
        return self.back_stack.peek() 
    
    def show_history(self):
        print("\n====  📋 History ====")
        for url in self.back_stack.items:
            print(f"📖 {url}")
        
    
s = Stack()
s.push("facebook.com")
s.push("youtube.com")
s.push("google.com")
print(f"Stack size: {s.size()}")
print(f"Top item: {s.peek()}")
print(f"Popped: {s.pop()}")
print(f"Stack size: {s.size()}")

browser = BrowserHistory()
browser.visit("google.com")
browser.visit("facebook.com")
browser.visit("youtube.com")
print(f"Current page: {browser.current_page()}")
print(f"⬅️ Going back: {browser.go_back()}")
print(f"Current page: {browser.current_page()}")
print(f"➡️ Going forward: {browser.go_forward()}")
browser.show_history()