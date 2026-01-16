from orm.entity_manager import EntityManager

class BaseRepo:
    def __init__(self, cls):
        self.cls = cls
        self.em = EntityManager()

    def create(self, obj):
        return self.em.save(obj)

    def get(self, *pk):
        return self.em.find_by_pk(self.cls, *pk)

    def update(self, obj):
        return self.em.update(obj)

    def delete(self, obj):
        return self.em.delete(obj)
