from dataclasses import dataclass
from enum import Enum
from typing import List
class Tag(Enum):
    P = "p"
    STRONG ="strong"
    II= "ii"
    DIV= "div"
    H1 = "h1"

@dataclass
class Node():
    tag: Tag
    children: str|List


def validate(tree: Node) -> bool:
    validator = True
    match tree.children:
        case str(text):
            match tree.tag:
                case Tag.DIV:
                    validator = False
        case list(items):
           
            match tree.tag:
                case Tag.DIV:
                    pass
                case _:
                    validator = False
            
            for item in items:
                match item:
                    case str(_):
                        pass
                    case Node():
                        if not validate(item):

                            validator = False
              
    
    return validator

def tree_to_html(tree: Node, indent: int) -> str:
    indent_str = " " * indent
    tag_name = tree.tag.value
    match tree.children:
        case str(text):
            return f"{indent_str}<{tag_name}>{text}</{tag_name}>"
        case list(children_list):
            result = f"{indent_str}<{tag_name}>"
            for child in children_list:
                result += tree_to_html(child, indent + 2) 
            result += f"{indent_str}</{tag_name}>"
            return result
        
print(tree_to_html(Node(Tag.DIV,[Node(Tag.H1, "Überschrift"), Node(Tag.H1, "Hurensohn"), Node(Tag.DIV,[Node(Tag.P, "Hurensohn"), Node(Tag.H1, "kotling")])]),0))

