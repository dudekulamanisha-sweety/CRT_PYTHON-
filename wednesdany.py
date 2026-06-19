front=0
rear=-1
queue=[None]*5
size=0
def enqueu(value):
    if size==len(queue):return queue  Overflow
        rear+=1
        queue[rear]=values