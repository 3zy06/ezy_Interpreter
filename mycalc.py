INTEGER = 'INTEGER'
PLUS = 'PLUS'
MINUS = 'MINUS'
MUL = 'MUL'
DIV = 'DIV'
OPEN_BRACKET = '('
CLOSE_BRACKET = ')'


class Token():
    def __init__(self, type, value):
        self.value = value
        self.type = type

    def __str__(self):
        return f"Token({self.type}, {self.value})"

    def __repr__(self):
        return self.__str__()


class Lexer():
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

            if self.current_char == '*':
                self.advance()
                return Token(MUL, '*')

            if self.current_char == '/':
                self.advance()
                return Token(DIV, '/')
            
            if self.current_char == ')':
                self.advance()
                return Token(CLOSE_BRACKET, ')')
            
            if self.current_char == '(':
                self.advance()
                return Token(OPEN_BRACKET, '(')

            if self.current_char.isdigit():                
                return Token(INTEGER, self.integer())




class Interpreter():

    def __init__(self, lexer):
        self.lexer = lexer
        self.current_Token = lexer.get_next_token()
    

    def eat(self, token_type):
        if self.current_Token.type == token_type:
            self.current_Token = self.lexer.get_next_token()
        else:
            self.error()

    def term(self):

        factor = self.check_brackets()
        while self.current_Token is not None and self.current_Token.type in (MUL, DIV):
            if(self.current_Token.type == MUL):
                self.eat(MUL)
                factor *= self.check_brackets()
            else:
                self.eat(DIV)
                factor //= self.check_brackets()
        return factor
    
    def check_brackets(self):
        if(self.current_Token.type == OPEN_BRACKET):
            self.eat(OPEN_BRACKET)
            value = self.brackets()
        else:
            value = self.current_Token.value
            self.eat(INTEGER)
        return value

    
    def brackets(self):
        result = self.term()

        while self.current_Token is not None and self.current_Token.type in (PLUS, MINUS, CLOSE_BRACKET):        
            if(self.current_Token.type == PLUS):
                self.eat(PLUS)
                result += self.term()
            elif (self.current_Token.type == MINUS):
                self.eat(MINUS)
                result -= self.term()
            else:
                self.eat(CLOSE_BRACKET)
                return result
            
        return result



    def expr(self):

        result = self.term()

        while self.current_Token is not None and self.current_Token.type in (PLUS, MINUS):        
            if(self.current_Token.type == PLUS):
                self.eat(PLUS)
                result += self.term()
            else:
                self.eat(MINUS)
                result -= self.term()

        return result
    

while True:
    try:
        text = input('calc> ')
    except EOFError:
        break
    if not text:
        continue
    lexer = Lexer(text)
    interpreter = Interpreter(lexer)
    result = interpreter.expr()
    print(result)