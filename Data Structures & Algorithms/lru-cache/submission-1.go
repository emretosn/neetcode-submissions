type Node struct {
	key, value 	int
	prev, next 	*Node
}

type LRUCache struct {
	cap int
	cache map[int]*Node
	right, left *Node
}

func Constructor(capacity int) LRUCache {
	lru := LRUCache{
		cap: capacity,
		cache: make(map[int]*Node),
		right: &Node{},
		left: &Node{},
	}
	lru.right.prev = lru.left
	lru.left.next = lru.right
	return lru
}

func (this *LRUCache) remove(node *Node) {
	node.next.prev = node.prev
	node.prev.next = node.next
}

func (this *LRUCache) insertRight(node *Node) {
	node.prev = this.right.prev
	node.next = this.right
	this.right.prev = node
	node.prev.next = node
}

func (this *LRUCache) Get(key int) int {
	if _, ok := this.cache[key]; ok {
		this.remove(this.cache[key])
		this.insertRight(this.cache[key])
		return this.cache[key].value
	}
	return -1
}

func (this *LRUCache) Put(key int, value int) {
	_, ok := this.cache[key]
	if !ok {
		if len(this.cache) == this.cap {
			delete(this.cache, this.left.next.key)
			this.remove(this.left.next)
		}
		this.cache[key] = &Node{
			key: key,
			value: value,
		}
	} else {
		this.cache[key].value = value
		this.remove(this.cache[key])
	}
	this.insertRight(this.cache[key])
}