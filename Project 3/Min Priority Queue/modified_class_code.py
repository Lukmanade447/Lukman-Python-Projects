from collections import deque
from n_tree import Tree

import random

from priority_queue import MinPriorityQueueList
from priority_queue import SortableItem

min_queue = MinPriorityQueueList()

# Add several items to the queue
items = [SortableItem(60), SortableItem(10), SortableItem(30), SortableItem(80), SortableItem(100)]
for item in items:
    min_queue.add(item)

# Show that items come off in the expected order (sorted)
while len(min_queue):
    print(min_queue.remove())


classification_system = Tree('Animalia')
classification_system.add_child('Chordata')
chordata = classification_system.children[0]

chordata.add_child("Mammalia")

mammalia = chordata.children[0]

mammalia.add_child('Diprotodontia')
mammalia.add_child('Primates')

diprotodontia = mammalia.children[0]
primates = mammalia.children[1]

diprotodontia.add_child('Quokka')
primates.add_child('Lemur')