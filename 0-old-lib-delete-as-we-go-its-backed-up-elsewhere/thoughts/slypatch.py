# I'm not sure whether this should be a patch.
# There may be a better way of doing this.

# Change this in yacc.py
    def __new__(meta, clsname, bases, attributes):
        del attributes['_']
        cls = super().__new__(meta, clsname, bases, attributes)
        cls._build(list(attributes.items()))
        return cls

# To this
    def __new__(meta, clsname, bases, attributes):
        del attributes['_']
        cls = super().__new__(meta, clsname, bases, attributes)
        for parentcls in cls.mro():
            attributes = parentcls.__dict__ | attributes
        cls._build(list(attributes.items()))
        return cls

