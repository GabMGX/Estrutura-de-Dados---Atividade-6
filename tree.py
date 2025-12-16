from node import Node


class Tree:
    def __init__(self) -> None:
        self.head: Node | None = None
    
    def insert(self, value: int) -> None:
        if not isinstance(value, int):
            raise ValueError("O valor inserido deve ser um inteiro.")

        node = Node(value)

        if not self.head:
            self.head = node
            print(f"Valor {value} inserido.")
            return
        
        cur_node: Node = self.head
        while True:
            if node < cur_node:
                if not cur_node.l:
                    cur_node.l = node
                    print(f"Valor {value} inserido.")
                    break
                cur_node = cur_node.l
                
            elif node > cur_node:
                if not cur_node.r:
                    cur_node.r = node
                    print(f"Valor {value} inserido.")
                    break
                cur_node = cur_node.r
            
            else:
                print(f"Valor {value} já está na arvore.")
                break
    
    def sorted_list(self) -> list[int]:
        itens: list[int] = []

        def _sorted_list(node: Node | None) -> None:
            if not node:
                return
            _sorted_list(node.l)
            itens.append(node.value)
            _sorted_list(node.r)
        
        _sorted_list(self.head)
        return itens