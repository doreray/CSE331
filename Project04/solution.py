"""
CSE331 Project 4 SS25
Circular Double-Ended Queue
solution.py
"""

from typing import TypeVar, List

T = TypeVar('T')


class CircularDeque:
    """
    Representation of a Circular Deque using an underlying python list
    """

    __slots__ = ['capacity', 'size', 'queue', 'front', 'back']

    def __init__(self, data: List[T] = None, front: int = 0, capacity: int = 4):
        """
        DO NOT MODIFY
        Initializes an instance of a CircularDeque
        :param data: starting data to add to the deque, for testing purposes
        :param front: where to begin the insertions, for testing purposes
        :param capacity: number of slots in the Deque
        """
        if data is None and front != 0:
            data = ['Start']  # front will get set to 0 by a front enqueue if the initial data is empty
        elif data is None:
            data = []

        self.capacity: int = capacity
        self.size: int = len(data)
        self.queue: List[T] = [None] * capacity
        self.back: int = (self.size + front - 1) % self.capacity if data else None
        self.front: int = front if data else None

        for index, value in enumerate(data):
            self.queue[(index + front) % capacity] = value

    def __str__(self) -> str:
        """
        DO NOT MODIFY
        Provides a string representation of a CircularDeque
        'F' indicates front value
        'B' indicates back value
        :return: the instance as a string
        """
        if self.size == 0:
            return "CircularDeque <empty>"

        str_list = ["CircularDeque <"]
        for i in range(self.capacity):
            str_list.append(f"{self.queue[i]}")
            if i == self.front:
                str_list.append('(F)')
            elif i == self.back:
                str_list.append('(B)')
            if i < self.capacity - 1:
                str_list.append(',')

        str_list.append(">")
        return "".join(str_list)

    __repr__ = __str__

    #
    # Your code goes here!
    #
    def __len__(self) -> int:
        """
        Returns the length/size of the circular deque
        :return: int of length
        """
        return self.size

    def is_empty(self) -> bool:
        """
        Returns a boolean indicating if the circular deque is empty.
        :return: true if empty, false if not
        """
        return (not self.size)

    def front_element(self) -> T:
        """
        Returns the first element in the circular deque.
        :return: front element
        """
        return self.queue[self.front] if (self.front is not None) else None

    def back_element(self) -> T:
        """
        Returns the last element in the circular deque.
        :return: back element
        """
        return self.queue[self.back] if (self.back is not None) else None

    def enqueue(self, value: T, front: bool = True) -> None:
        """
        Add a value to either the front or back of the circular deque based off the parameter front.
        Call grow() if size reaches capacity
        :param value: value to be added into the deque
        :param front: bool to determine whether to add to the front or back
        :return: None
        """
        if self.size == self.capacity:
            self.grow()

        if self.size == 0:
            self.back = 0
            self.front = 0
            
        else:
            if front:
                self.front = (self.front - 1) % self.capacity

            else:
                self.back = (self.back + 1) % self.capacity

        self.queue[self.front if front else self.back] = value

        self.size += 1

        if self.size == self.capacity:
            self.grow()

    def dequeue(self, front: bool = True) -> T:
        """
        Remove an item from the queue.
        Call shrink() if size less than or equal to 1/4 capacity and 1/2 current capacity is greater or equal 4.
        :param front: bool to determine whether to remove the front or back element
        return: the value of the element being removed, None if empty
        """      
        if self.size == 0:
            return
        
        if front:
            value = self.queue[self.front]
            self.front = (self.front + 1) % self.capacity
        else:
            value = self.queue[self.back]
            self.back = (self.back - 1) % self.capacity
        
        self.size -= 1

        if self.size == 0: #After dequeue
            self.front = self.back = None

        if self.size <= self.capacity // 4 and self.capacity // 2 >= 4:
            self.shrink()

        return value   
    def grow(self) -> None:
        """
        Double the capacity of the Circular Deque
        Copies the value from old Circular Deque to the new one
        Change the current Circular Deque to the newly created one
        Set front index to 0 and back index to size - 1
        """
        capacity = self.capacity * 2
        queue = [None] * capacity

        for i in range(self.size):
            queue[i] = self.queue[(self.front + i) % self.capacity]

        self.queue = queue
        self.capacity = capacity
        self.front = 0 #Index of starting pointer
        self.back = self.size - 1

    def shrink(self) -> None:
        """
        Half the capacity of the Circular Deque
        Copies the value from old Circular Deque to the new one
        Change the current Circular Deque to the newly created one
        Set front index to 0 and back index to size - 1
        """
        capacity = self.capacity // 2
        queue = [None] * capacity

        for i in range(self.size):
            queue[i] = self.queue[(self.front + i) % self.capacity]

        self.queue = queue
        self.capacity = capacity
        self.front = 0
        self.back = self.size - 1

def find_max_wind_speeds(numbers: List[int], size: int) -> List[int]:
    """
    Takes in a list of numbers and a sliding window size 
    and returns a list containing the maximum value of
    the sliding window at each iteration step.
    :param numbers: A list of numbers that the sliding window will be moving through
    :param size: Size of the window
    :return: A list of max numbers within the sliding window each iteration
    """
    #Base case
    if size <= 0:
        return []
    
    cd = CircularDeque()
    result = []

    for i in range(len(numbers)):
        #Delete elements in front of window
        while not cd.is_empty() and cd.front_element() < i - size + 1:
            cd.dequeue()

        #Delete elements smaller than the current element
        while not cd.is_empty() and numbers[cd.back_element()] < numbers[i]:
            cd.dequeue(front=False)

        #Add current element's index to the end of deque
        cd.enqueue(i, front=False)

        if i >= size - 1:
            result.append(numbers[cd.front_element()])            

    return result    


def max_wind_variability_score(wind_speeds: List[int]) -> int:
    """
    Takes in a list of numbers and calculates the maximum wind variability score
    by finding the largest sum of non-adjacent numbers.
    :param wind_speeds: A list of wind speeds to be worked on
    :return: An int of the maximum wind variability score
    """
    #Base case
    if not wind_speeds:
        return 0

    if len(wind_speeds) == 1:
        return wind_speeds[0]
    
    arr = [0] * len(wind_speeds)
    arr[0] = wind_speeds[0]
    arr[1] = max(wind_speeds[0], wind_speeds[1])
    
    for i in range(2, len(wind_speeds)):
        arr[i] = max(arr[i-1], arr[i-2] + wind_speeds[i])

    return arr[-1]
