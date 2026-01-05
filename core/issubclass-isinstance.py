#!/usr/bin/python3

# ISSUBCLASS

print("issubclass(set, frozenset) == %s" % issubclass(set, frozenset))
print("issubclass(set, object) == %s" % issubclass(set, object))


print("issubclass(object, type) == %s" % issubclass(object, type))
print("issubclass(object, object) == %s" % issubclass(object, object))
print("issubclass(type, object) == %s" % issubclass(type, object))

# ISINSTANCE

# The string class is not a string
print("isinstance(str, str) == %s" % isinstance(str, str))
# The int class is not an int
print("isinstance(int, int) == %s" % isinstance(int, int))

# But the object class *is* an object!
print("isinstance(object, object) == %s" % isinstance(object, object))
# And the type class *is* a type!
print("isinstance(type, type) == %s" % isinstance(type, type))

