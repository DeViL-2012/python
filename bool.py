def and_(a, b):
    if not a:
        return a
    else:
        return b
    
print(and_(0, "hello"))
print(and_(True, "hello"))
print(and_("", 123))
print(and_(10, 123))
    