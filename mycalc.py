INTEGER = 'INTEGER'
PLUS = 'PLUS'
MINUS = 'MINUS'


class Token():
    def __init__(self, type, value):
        self.value = value
        self.type = type

    def __str__(self):
        return f"Token({self.type}, {self.value})"

    def __repr__(self):
        return self.__str__()
    

class Interpreter():
    def __init__(self, text):
        self.text = text
        self.pos = 0;

        self.current_Token = None
        self.current_char = self.text[self.pos]

    def advance(self):
        self.pos += 1
        if self.pos >= len(self.text):
            self.current_char = None
        else:
            self.current_char = self.text[self.pos]
        

    def skip_whitespace(self):
        while self.current_char is not None and self.current_char.isspace():
            self.advance()


    def error(self):
        raise Exception("Error Parsing Input")

    def integer(self):
        val = 0
        while(self.current_char is not None and self.current_char.isdigit()):
            val *= 10
            val += int(self.current_char)
            self.advance()
        return val

    def get_next_token(self):
        while self.current_char is not None:
            
            if self.current_char.isspace():
                self.skip_whitespace()
                continue

            if self.current_char == '+':
                self.advance()
                return Token(PLUS, '+')

            if self.current_char == '-':
                self.advance()
                return Token(MINUS, '-')

            if self.current_char.isdigit():                
                return Token(INTEGER, self.integer())

    def eat(self, token_type):
        if self.current_Token.type == token_type:
            self.current_Token = self.get_next_token()
        else:
            self.error()


    def expr(self):

        self.current_Token = self.get_next_token()
        left = self.current_Token
        self.eat(INTEGER)


        while self.current_char is not None:        
            op = self.current_Token
            if(op.type == PLUS):
                self.eat(PLUS)
            else:
                self.eat(MINUS)

            right = self.current_Token
            self.eat(INTEGER)


            if(op.type == PLUS):
                left.value = left.value + right.value
            else:
                left.value = left.value - right.value

        return left.value
    

while True:
    try:
        text = input('calc> ')
    except EOFError:
        break
    if not text:
        continue
    interpreter = Interpreter(text)
    result = interpreter.expr()
    print(result)