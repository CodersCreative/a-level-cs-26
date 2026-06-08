from typing import Generic, TypeVar; 
import random;
import copy;

StackT = TypeVar("StackT");

class Stack(Generic[StackT]):
    def __init__(self, children : list[StackT], length = None):
        if length is None:
            self.children = children;
        else:
            self.children = children[0:length];
        self.length = length;

    def push(self, child : StackT) -> bool:
        if self.length is None or len(self.children) < self.length:
            self.children.append(child);
            return True;
        return False;

    def pop(self) -> StackT | None:
        if len(self.children) > 0:
            return self.children.pop();

    def __iter__(self):
        return iter(self.children);

    def __str__(self) -> str:
        return str(self.children);

CSStackT = TypeVar("CSStackT")

class CSStack(Generic[CSStackT]):
    def __init__(self, children : list[CSStackT], length = None):
        if length is None:
            self.children = children;
            self.top = -1;
        else:
            self.children = children[0:length];
            self.top = length - 1;
        self.length = length;

    def push(self, child : CSStackT) -> bool:
        if self.length is None or len(self.children) < self.length:
            if len(self.children) >= self.top:
                self.children[self.top] = child;
            else:
                self.children.append(child);
            self.top += 1;
            return True;
        return False;

    def pop(self) -> CSStackT | None:
        if self.top >= 0:
            itm = self.children[self.top];
            self.top -= 1;
            return itm;

    def __iter__(self):
        return iter(self.children[0:(self.top + 1)]);

    def __str__(self) -> str:
        return str(self.children[0:(self.top + 1)]);

CSQueueT = TypeVar("CSQueueT");

class CSQueue(Generic[CSQueueT]):
    def __init__(self, children : list[CSQueueT], length = 10):
        if length >= len(children):
            self.children = children;
        else:
            self.children = children[0:length];

        if len(self.children) <= 0:
            self.front = 0;
            self.back = -1;
        else:
            self.front = 0;
            self.back = len(self.children) - 1;
            
        self.length = length;

    def __repr__(self) -> str:
        return "back={}, front={}, children={}".format(self.back, self.front, self.children);
        
    def push(self, child : CSQueueT):
        if self.back + 1 >= self.length and self.front > 0:
            self.back = 0;
            self.children[self.back] = child;
            self.back += 1;            
        elif self.back < self.front:
            self.children[self.back] = child;
            self.back += 1;
        elif self.back < self.length - 1:
            self.children.append(child);
            self.back += 1;

    def force_push(self, child : CSQueueT):
        if self.back == self.front:
            self.pop_front();
        self.push(child);

    def pop_front(self) -> CSQueueT | None:
        if len(self.children) > 0:                
            itm = self.children[self.front];
            self.front += 1;
            if self.front > self.length:
                self.front = 0;
            return itm;
 
    def pop(self) -> CSQueueT | None:
        if len(self.children) > 0:                
            itm = self.children[self.back];
            self.back -= 1;
            if self.back < 0:
                self.back = self.length;
            return itm;

    def to_list(self) -> list[CSQueueT]:
        if self.front < self.back:
            return self.children[self.front:self.back + 1];
        lst = self.children[self.front:self.length];
        lst.extend(self.children[0:self.back]);
        return lst;

    def __iter__(self):
        return iter(self.to_list());    

    def __str__(self):      
        return str(self.to_list());

QueueT = TypeVar("QueueT");

class Queue(Generic[QueueT]):
    def __init__(self, children : list[QueueT], length = None):
        if length is None:
            self.children = children;
        else:
            self.children = children[0:length];
        self.length = length;

    def push(self, child : QueueT) -> bool:
        if self.length is None or len(self.children) < self.length:
            self.children.append(child);
            return True;
        return False;

    def pop(self) -> QueueT | None:
        if len(self.children) > 0:
            return self.children.pop(0);

    def __iter__(self):
        return iter(self.children);

    def __str__(self) -> str:
        return str(self.children);        

LinkedListT = TypeVar("LinkedListT");

class LinkedList(Generic[LinkedListT]):
    def __init__(self, values : list[LinkedListT]):
        self.start_pointer = 0;
        if len(values) <= 0:
            self.start_pointer -= 1;
        self.heap_pointer = len(values);
        self.pointers = [i+1 for i in range(self.heap_pointer)];
        self.heap = values;

    def push(self, value : LinkedListT):
        self.pointers.append(len(self.pointers) + 1);
        self.heap.append(value);
        self.heap_pointer += 1;

    def __getitem__(self, index : int) -> LinkedListT | None:
        pointer = self.start_pointer;
        idx = 0;
        while True:
            if idx == index:
                return self.heap[pointer]; 
            elif idx < len(self.pointers) and pointer < len(self.pointers):
                pointer = self.pointers[pointer];
                idx += 1;
            else:
                break;

    def __setitem__(self, index : int, value : LinkedListT):
        pointer = self.start_pointer;
        idx = 0;
        while True:
            if idx == index:
                self.heap[pointer] = value;
                break; 
            elif idx < len(self.pointers) and pointer < len(self.pointers):
                pointer = self.pointers[pointer];
                idx += 1;
            else:
                break;

    def delete(self, index : int) -> LinkedListT | None:
        pointer = self.start_pointer;
        idx = 0;
        while True:
            if idx == index:
                prev = self.pointers[pointer];
                for i in range(len(self.pointers)):
                    if self.pointers[i] == pointer:
                        self.pointers[i] = prev;
                break; 
            elif idx < len(self.pointers) and pointer < len(self.pointers):
                pointer = self.pointers[pointer];
                idx += 1;
            else:
                break;       

    def insert(self, index : int, value : LinkedListT):
        if len(self.heap) > self.heap_pointer:
            self.heap[heap_pointer] = value;
        else:
            self.heap.append(value);
            
        pointer = self.start_pointer;
        idx = 0;
        while True:
            if idx == index:
                prev = self.pointers[pointer];

                for i in range(len(self.pointers)):
                    if self.pointers[i] == self.heap_pointer:
                        self.pointers[i] = self.heap_pointer + 1;
                self.pointers[pointer] = self.heap_pointer;

                if len(self.pointers) > self.heap_pointer:
                    self.pointers[heap_pointer] = prev;
                else:
                    self.pointers.append(prev);
                break;
                                    
            elif idx < len(self.pointers) and pointer < len(self.pointers):
                pointer = self.pointers[pointer];
                idx += 1;
            else:
                break;
        self.heap_pointer += 1;

    def to_list(self) -> list[LinkedListT]:
        lst = [];

        pointer = self.start_pointer;
        while pointer < len(self.heap) and pointer < len(self.pointers):
            lst.append(self.heap[pointer]);
            pointer = self.pointers[pointer];            
                
        return lst; 

    def __iter__(self):
        return iter(self.to_list());    

    def __str__(self) -> str:
        return str(self.to_list());

    def __repr__(self) -> str:
        return "heap : {}, pointers : {}, start_pointer : {}, heap_pointer : {}".format(self.heap, self.pointers, self.start_pointer, self.heap_pointer); 


NodeT = TypeVar("NodeT");

class Node(Generic[NodeT]):
    def __init__(self, values : list[NodeT]):
        if len(values) == 1:
            self.value = values.pop(0);
            self.next = None;
        else:
            self.value = values.pop(0);
            self.next = Node(values);

    def to_list(self) -> list[NodeT]:
        lst = [self.value];
        if self.next is not None:
            lst.extend(self.next.to_list());
        return lst;

    def __getitem__(self, index : int) -> NodeT | None:
        if index == 0:
            return self.value;
        elif index < 0 or self.next is None:
            return None;
        return self.next[index - 1];

    def push(self, value : NodeT):
        if self.next is None:
            self.next = Node([value]);
        else:
            self.next.push(value);

    def insert(self, index : int, value : NodeT):
        if index == 0:
            prev = self.next;
            new_node = Node([value]);
            new_node.next = prev;
            self.next = new_node;
        elif index > 0 and self.next is not None:
            self.next.insert(index - 1, value);

    def __setitem__(self, index : int, value : NodeT):
        if index == 0:
            self.value = value;
        elif index > 0 and self.next is not None:
            self.next[index - 1] = value;
    
    def __iter__(self):
        return iter(self.to_list());    

    def __str__(self):      
        return str(self.to_list());

BNodeT = TypeVar("BNodeT");

class BNode(Generic[BNodeT]):
    def __init__(self, values : list[BNodeT]):
        values = values.sort()
        match len(values):
            case 0:
                self.value = None
                self.left = None
                self.right = None
            case 1:
                self.value = values.pop(0);
                self.left = None;
                self.right = None;
            case 2:
                self.value = values.pop(0);
                self.left = None;
                self.right = None;
            case _:
                half_length = len(values) // 2
                self.value = values.pop(half_length);
                self.left = Node(values[0:(half_length-1)]);
                self.right = Node(values[(half_length+1):])
            
    def to_list(self) -> list[BNodeT]:
        lst = [self.value];
        if self.next is not None:
            lst.extend(self.next.to_list());
        return lst;

    def __getitem__(self, index : int) -> BNodeT | None:
        if index == 0:
            return self.value;
        elif index < 0 or self.next is None:
            return None;
        return self.next[index - 1];

    def push(self, value : BNodeT):
        if self.value is None:
            self.value = value  
        elif self.right is None and self.left is None:
            self.left = BNode([value])
        elif self.right is None and self.left is not None:
            if self.left.value > self.value:
                self.left.push(value)
            else:
                self.right = BNode([value])
        elif self.left is None and self.right is not None:
            if self.right.value < self.value:
                self.right.push(value)
            else:
                self.left = BNode([value])
        else:
            if self.right.value < value:
                self.right.push(value)
            elif self.left.value > value:
                self.left.push(value)
            else:
                tmp = self.left.value
                self.left.value = value
                self.left.push(tmp)
                
    def __iter__(self):
        return iter(self.to_list());    

    def __str__(self):      
        return str(self.to_list());



def search[T](l : list[T], itm : T) -> T | None:
    for i in range(len(l)):
        if l[i] == itm:
            return i;

def binary_search[T](l : list[T], itm : T, descending : bool = False) -> T | None:
    lower = 0;
    upper = len(l);

    while lower <= upper:
        middle = (upper - lower) // 2 + lower;
        if middle >= len(l):
            return None;
        if l[middle] == itm:
            return middle;
        elif descending:
            if l[middle] < itm:
                upper = middle - 1;
            else:
                lower = middle + 1;
        else:         
            if l[middle] > itm:
                upper = middle - 1;
            else:
                lower = middle + 1;

def insertion_sort[T](l : list[T]):
    for i in range(1, len(l)):
        current_value = l[i];
        pointer = i - 1;
        while pointer >= 0 and current_value < l[pointer]:
            l[pointer + 1] = l[pointer];
            pointer -= 1;
        l[pointer + 1] = current_value
    
def print_searches[T](l : list[T], itm : T):
    print("Searching for {} in {}".format(itm, l));
    result = search(l, itm);
    if result is None:
        print("Not Found");
    else:
        print("Found index using linear search : {}".format(result));   

    insertion_sort(l);
    print("Searching for {} in {}".format(itm, l));
    result = binary_search(l, itm);
    if result is None:
        print("Not Found");
    else:
        print("Found index using binary search : {}".format(result));   
    

def random_list(amt : int) -> list[int]:
    return [int(random.randrange(0, amt)) for i in range(10)];

if __name__ == "__main__":
    target_num = 0;

    while True:
        try:
            target_num = int(input("What number would you want? "));
            break;
        except Exception:
            print("Please input a valid number");
            

    l_num = [10, 90, 30, 50, 60, 100, 300, 40, 70, 90, 100];    
    print_searches(l_num, target_num);

    target_str = input("What string are you looking for? ");
    l_str = ["Hello", "Hi", "Morning", "Afternoon", "Hey", "Howdy", "Evening", "Bye"];
    print_searches(l_str, target_str);

    stack = Stack[int](l_num, length=5);
    print(stack);

    queue = Queue[int](l_num, length=5);
    print(queue);

    print("--- CS-like Queue ---");

    cs_queue = CSQueue[int](l_num, 5);
    cs_queue.pop_front();
    cs_queue.push(9);    
    cs_queue.pop_front();        
    cs_queue.push(90);
    cs_queue.force_push(900);
    print(cs_queue);

    print("--- Normal Linked List ---");
    linked_list = Node[str](copy.deepcopy(l_str));
    linked_list[3] = "How are you doing?";
    print(linked_list);


    print("--- CS-like Linked List ---");
    cs_linked_list = LinkedList[str](l_str);
    print(cs_linked_list);    
    cs_linked_list[3] = "Welcome";
    print(repr(cs_linked_list));
    print(cs_linked_list);
    print("");
    cs_linked_list.insert(3, "Inserted");
    print(repr(cs_linked_list));    

    print("");
    print(cs_linked_list);

    print("");
    cs_linked_list.delete(4);
    print(repr(cs_linked_list));    
    print(cs_linked_list);
    cs_linked_list.push("Pushed");
    print(repr(cs_linked_list));    
    print(cs_linked_list);
