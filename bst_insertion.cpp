#include <bits/stdc++.h>

using namespace std;

class Node {
    public:
        int data;
        Node *left;
        Node *right;
        Node(int d) {
            data = d;
            left = NULL;
            right = NULL;
        }
};

class Solution {
    public:
        void preOrder(Node *root) {
            if (root == NULL) {
                return;
            }
            std::cout << root->data << " ";
            preOrder(root->left);
            preOrder(root->right);
        }

    Node * insert(Node * root, int data) {
        Node* nuevo = new Node(data);
        if (root == NULL) {
            return nuevo;
        }
        
        Node* actual =root;
        while (true) {
            if (data < actual ->data) {
                if (actual->left ==NULL) {
                    actual->left = nuevo;
                    break;
                }
                actual = actual->left;
                
            } else {
                if (actual->right == NULL) {
                    actual->right = nuevo;
                    break;
                }
                actual = actual->right;
            }
        }
        
        return root;
    }

};

int main() {

    Solution myTree;
    Node* root = NULL;

    int t;
    int data;

    std::cin >> t;

    while (t-- > 0) {
        std::cin >> data;
        root = myTree.insert(root, data);
    }

    myTree.preOrder(root);

    return 0;
}
