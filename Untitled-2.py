te_left_x(self, x):
        if self.root is None:
            print('empty')
            return
        else:
            self.pdelete_left_x(self.root, x)
    def pdelete_left_x(self, node, x):
        if node != None:
            if node.Lchild:
                if node.Lchild.data == x:
                    if node.Lchild.Lchild != None:
                        del(node.Lchild.Lchild)
                        node.Lchild.Lchild = None
                        return
                self.pdelete_left_x(node.Lchild, x)
                self.pdelete_left_x(node.Rchild, x)
            
            if node.Rchild:
                if node.Rchild.data == x:
                    if node.Rchild.Lchild != None:
                        del(node.Rchild.Lchild)
                        node.Rchild.Lchild = None
                        return
                self.pdelete_left_x(node.Lchild, x)
                self.pdelete_left_x(node.Rchild, x)
            
            if node.data == x:
                if node.Lchild != None:
                    node.Lchild = None
                    return 
    def delete_right_x(self, x):
        if self.root is None:
            print("empty")
        else:
            return self.pdelete_right_x(self.root, x)
    def pdelete_right_x(self, node, x):
        if node != None:
            if node.Lchild:
                if node.Lchild.data == x:
                    if node.Lchild.Rchild != None:
                        del(node.Lchild.Rchild)
                        node.Lchild.Rchild = None
                        return
                self.pdelete_right_x(node.Lchild, x)
                self.pdelete_right_x(node.Rchild, x)
            if node.Rchild:
                if node.Rchild.data == x:
                    if node.Rchild.Rchild != None:
                        del(node.Rchild.Rchild)
                        node.Rchild.Rchild = None
                        return
                self.pdelete_right_x(node.Lchild, x)
                self.pdelete_right_x(node.Rchild, x)
            if node.data == x:
                if node.Rchild != None:
                    node.Rchild = None
                    return