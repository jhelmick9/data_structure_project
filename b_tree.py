
class BTreeNode:
    def __init__(self, leaf=True):
        self.players = []
        self.children = []
        self.leaf = leaf


class BTree:
    def __init__(self, t=3):
        self.root = BTreeNode()
        self.t = t
    #checks if the root node is full if it is then it creates a new root and splits the old root into two children. If the root is not full it inserts the player into the child node.
    def insert(self, player):
        root = self.root

        if len(root.players) == 2 * self.t - 1:
            new_root = BTreeNode(leaf=False)
            new_root.children.append(root)

            self.root = new_root
            self.split_child(new_root, 0)
            self.insert_non_full(new_root, player)

        else:
            self.insert_non_full(root, player)
    #Splits a full node into 2 smaller nodes and moves the middle player into the parent node
    def split_child(self, parent, index):
        t = self.t

        full_node = parent.children[index]
        new_node = BTreeNode(leaf=full_node.leaf)

        middle_player = full_node.players[t - 1]

        new_node.players = full_node.players[t:]
        full_node.players = full_node.players[:t - 1]

        if not full_node.leaf:
            new_node.children = full_node.children[t:]
            full_node.children = full_node.children[:t]

        parent.players.insert(index, middle_player)
        parent.children.insert(index + 1, new_node)

    # insert a new player into a non-full node
    def insert_non_full(self, node, player):
        player_id = player["id"]
        i = len(node.players) - 1

        if node.leaf:
            node.players.append(player)

            while i >= 0 and player_id < node.players[i]["id"]:
                node.players[i + 1] = node.players[i]
                i -= 1

            node.players[i + 1] = player

        else:
            while i >= 0 and player_id < node.players[i]["id"]:
                i -= 1

            i += 1

            if len(node.children[i].players) == 2 * self.t - 1:
                self.split_child(node, i)

                if player_id > node.players[i]["id"]:
                    i += 1

            self.insert_non_full(node.children[i], player)

    #search for a player in the B-Tree 
    def search(self, target_id):
        node = self.root
        comparisons = 0

        while True:
            i = 0

            while i < len(node.players):
                comparisons += 1
                current_id = node.players[i]["id"]

                if target_id == current_id:
                    return node.players[i], comparisons

                if target_id < current_id:
                    break

                i += 1

            if node.leaf:
                return None, comparisons

            node = node.children[i]
