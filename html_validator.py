class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()
    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]
    def is_empty(self):
        return len(self.items) == 0
class html_validator:
    VOID_TAGS = ['br', 'hr', 'img', 'meta', 'link', 'input']
    def __init__(self, source):
        self.source = source
        self.stack = Stack()
        self.tokens = []
        self.doctype_seen = False
        self.root_seen = False
        self.root_closed = False
        self.html_children = []
    def error(self, line, message):
        raise ValueError(f"Line {line}: {message}")
    def tokenize(self):
        i = 0
        line = 1
        length = len(self.source)
        while i < length:
            if self.source[i] != '<':
                start = i
                start_line = line
                while i < length and self.source[i] != '<':
                    if self.source[i] == '\n':
                        line += 1
                    i += 1
                self.tokens.append(('text', self.source[start:i], start_line))
                continue
            start_line = line
            if self.source.startswith('<!--', i):
                end = self.source.find('-->', i + 4)
                if end == -1:
                    self.error(start_line, 'Unfinished comment')
                comment = self.source[i:end + 3]
                line += comment.count('\n')
                i = end + 3
                self.tokens.append(('comment', comment, start_line))
                continue
            start = i
            i += 1
            quote = None
            while i < length:
                char = self.source[i]
                if quote:
                    if char == quote:
                        quote = None
                elif char == '"' or char == "'":
                    quote = char
                elif char == '>':
                    break
                i += 1
            if i >= length:
                self.error(start_line, 'Unfinished tag or markup')
            content = self.source[start + 1:i]
            line += self.source[start:i + 1].count('\n')
            i += 1
            if content.strip().lower() == '!doctype html':
                self.tokens.append(('doctype', content, start_line))
            elif content.lower().startswith('!doctype'):
                self.error(start_line, 'Invalid doctype')
            elif content.startswith('!') or content.startswith('?'):
                self.error(start_line, 'Malformed declaration')
            else:
                self.tokens.append(('tag', content, start_line))
        return self.tokens
    def parse_tag(self, content, line):
        if not content:
            self.error(line, 'Empty tag')
        closing = content.startswith('/')
        if closing:
            name = content[1:]
            if not name or not name[0].isalpha():
                self.error(line, 'Malformed closing tag')
            i = 0
            while i < len(name) and (name[i].isalnum() or name[i] in '-:_'):
                i += 1
            tag_name = name[:i].lower()
            if name[i:].strip():
                self.error(line, 'Attributes are not allowed in closing tags')
            return 'closing', tag_name, False
        i = 0
        if not content[0].isalpha():
            self.error(line, 'Malformed opening tag')
        while i < len(content) and (content[i].isalnum() or content[i] in '-:_'):
            i += 1
        tag_name = content[:i].lower()
        while i < len(content):
            if content[i].isspace():
                i += 1
                continue
            if content[i] == '/':
                if content[i + 1:].strip():
                    self.error(line, 'Malformed self-closing tag')
                return 'opening', tag_name, True
            start = i
            while i < len(content) and (content[i].isalnum() or content[i] in '-:_'):
                i += 1
            if start == i:
                self.error(line, 'Malformed attribute')
            while i < len(content) and content[i].isspace():
                i += 1
            if i < len(content) and content[i] == '=':
                i += 1
                while i < len(content) and content[i].isspace():
                    i += 1
                if i >= len(content) or content[i] not in "\"'":
                    self.error(line, 'Attribute value must be quoted')
                quote = content[i]
                i += 1
                while i < len(content) and content[i] != quote:
                    i += 1
                if i >= len(content):
                    self.error(line, 'Unfinished attribute value')
                i += 1
            else:
                self.error(line, 'Attribute must have a quoted value')
        return 'opening', tag_name, False
    def validate(self):
        self.tokenize()
        for kind, content, line in self.tokens:
            if kind == 'comment':
                continue
            if kind == 'text':
                if not self.stack.is_empty():
                    parent = self.stack.peek()['name']
                    if parent in ['html', 'head'] and content.strip():
                        self.error(line, f'Text is not allowed directly inside <{parent}>')
                elif content.strip():
                    self.error(line, 'Text is not allowed outside the HTML root')
                continue
            if kind == 'doctype':
                if self.doctype_seen:
                    self.error(line, 'Duplicate doctype')
                if self.root_seen:
                    self.error(line, 'Doctype must appear before <html>')
                self.doctype_seen = True
                continue
            tag_type, tag_name, self_closing = self.parse_tag(content, line)
            if tag_type == 'opening':
                if self.root_closed:
                    self.error(line, f'<{tag_name}> is outside the HTML root')
                if tag_name == 'html':
                    if not self.doctype_seen:
                        self.error(line, 'Missing <!DOCTYPE html> before <html>')
                    if self.root_seen:
                        self.error(line, 'Multiple <html> roots')
                    if not self.stack.is_empty():
                        self.error(line, '<html> cannot be nested')
                    self.root_seen = True
                elif tag_name in ['head', 'body']:
                    if self.stack.is_empty() or self.stack.peek()['name'] != 'html':
                        self.error(line, f'<{tag_name}> must be a direct child of <html>')
                    expected = 'head' if len(self.html_children) == 0 else 'body'
                    if len(self.html_children) >= 2 or tag_name != expected:
                        self.error(line, f'Expected <{expected}>, found <{tag_name}>')
                    if self_closing:
                        self.error(line, f'<{tag_name}> cannot be self-closing')
                    self.html_children.append(tag_name)
                else:
                    if not self.root_seen:
                        self.error(line, f'<{tag_name}> is outside the HTML root')
                    if self.stack.is_empty():
                        self.error(line, f'<{tag_name}> must be inside <html>')
                    if self.stack.peek()['name'] == 'html':
                        self.error(line, 'Only <head> and <body> are allowed inside <html>')
                if tag_name in ['html', 'head', 'body'] and self_closing:
                    self.error(line, f'<{tag_name}> cannot be self-closing')
                if tag_name in self.VOID_TAGS:
                    continue
                if self_closing:
                    self.error(line, f'Non-void tag <{tag_name}> cannot be self-closing')
                self.stack.push({'name': tag_name, 'line': line})
            else:
                if tag_name in self.VOID_TAGS:
                    self.error(line, f'Void tag </{tag_name}> cannot have a closing tag')
                if self.stack.is_empty():
                    self.error(line, f'Unexpected closing tag </{tag_name}>')
                top = self.stack.peek()
                if top['name'] != tag_name:
                    self.error(line, f'Expected </{top["name"]}>, found </{tag_name}>')
                self.stack.pop()
                if tag_name == 'html':
                    self.root_closed = True
                    if self.html_children != ['head', 'body']:
                        self.error(line, 'HTML must contain exactly <head> followed by <body>')
        if not self.doctype_seen:
            self.error(1, 'Missing <!DOCTYPE html>')
        if not self.root_seen:
            self.error(1, 'Missing <html> root')
        if not self.stack.is_empty():
            top = self.stack.peek()
            self.error(top['line'], f'Unclosed tag <{top["name"]}>')
        if not self.root_closed:
            self.error(1, 'Missing closing </html>')
        if self.html_children != ['head', 'body']:
            self.error(1, 'HTML must contain exactly <head> followed by <body>')
        return True
def main():
    import sys
    if len(sys.argv) != 2:
        print('Usage: python html_validator.py <file.html>')
        return
    file_path = sys.argv[1]
    if not file_path.lower().endswith('.html'):
        print('Error: Please provide an .html file.')
        return
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            source = file.read()
    except (OSError, UnicodeError) as e:
        print(f'Error: Cannot read file: {e}')
        return
    try:
        validator = html_validator(source)
        validator.validate()
        print('Valid HTML under the assignment rules.')
    except ValueError as e:
        print(e)
if __name__ == '__main__':
    main()
