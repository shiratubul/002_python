class CountedObject:
    count = 0
    alive_obj=0

    def __init__(self):
        CountedObject.count += 1
        CountedObject.alive_obj += 1
        self.number_serial = CountedObject.count

    def __del__(self):
        CountedObject.alive_obj -= 1


    @staticmethod
    def allocated_num():
        return CountedObject.alive_obj

obj=CountedObject()
obj=CountedObject()
print(f"count: {CountedObject.count}")
print(f"alive_obj: {CountedObject.allocated_num()}")

