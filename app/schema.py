from unicodedata import category, name
import graphene
from graphene_django import DjangoObjectType
from .models import Category, Lesson


class LessonType(DjangoObjectType):
    class Meta:
        model = Lesson
        fields = "__all__"


class CategoryType(DjangoObjectType):
    lessons = graphene.List(LessonType)

    class Meta:
        model = Category
        fields = ("id", "name")

    def resolve_lessons(self, info):
        return self.lessons.all()



class Query(graphene.ObjectType):
    all_lessons = graphene.List(LessonType)
    category_by_name = graphene.Field(
        CategoryType,
        name=graphene.String(required=True)
    )

    def resolve_all_lessons(root, info):
        return Lesson.objects.all()

    def resolve_category_by_name(root, info, name):
        return Category.objects.filter(name=name).first()


class CreateCategory(graphene.Mutation):
    category = graphene.Field(CategoryType)

    class Arguments:
        name = graphene.String(required=True)

    def mutate(self, info, name):
        category = Category.objects.create(name=name)
        return CreateCategory(category=category)


class UpdateCategory(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)
        name = graphene.String(required=True)

    category = graphene.Field(CategoryType)

    def mutate(self, info, id, name):
        try:
            category = Category.objects.get(pk=id)
            category.name = name
            category.save()
            return UpdateCategory(category=category)
        except Category.DoesNotExist:
            raise Exception(f"Category with ID {id} not found.")


class DeleteCategory(graphene.Mutation):
    ok = graphene.Boolean()

    class Arguments:
        id = graphene.ID(required=True)

    def mutate(self, info, id):
        Category.objects.filter(pk=id).delete()
        return DeleteCategory(ok=True)


class LessonCreate(graphene.Mutation):
    lesson = graphene.Field(LessonType)

    class Arguments:
        title = graphene.String(required=True)
        description = graphene.String(required=True)
        category_id = graphene.ID(required=True)

    def mutate(self, info, title, description, category_id):
        category = Category.objects.filter(pk=category_id).first()
        if not category:
            raise Exception("Category not found")

        lesson = Lesson.objects.create(
            title=title,
            description=description,
            category=category
        )
        return LessonCreate(lesson=lesson)



class UpdateLesson(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)
        title = graphene.String(required=True)
        description = graphene.String(required=True)

    lesson = graphene.Field(LessonType)

    def mutate(self, info, id, title, description):
        try:
            lesson = Lesson.objects.get(pk=id)
            lesson.title = title
            lesson.description = description
            lesson.save()
            return UpdateLesson(lesson=lesson)
        except Lesson.DoesNotExist:
            raise Exception(f"Lesson with ID {id} not found.")

    def mutate(self, info, id, title, description):
        try:
            lesson = Lesson.objects.get(pk=id)
            lesson.title = title
            lesson.description = description
            lesson.save()
            return UpdateLesson(lesson=lesson)
        except Lesson.DoesNotExist:
            raise Exception(f"Lesson with ID {id} not found.")

class DeleteLesson(graphene.Mutation):
    ok = graphene.Boolean()

    class Arguments:
        id = graphene.ID(required=True)

    def mutate(self, info, id):
        Lesson.objects.filter(pk=id).delete()
        return DeleteLesson(ok=True)


class Mutation(graphene.ObjectType):
    create_category = CreateCategory.Field()
    update_category = UpdateCategory.Field()
    delete_category = DeleteCategory.Field()
    lesson_create = LessonCreate.Field()
    lesson_update = UpdateLesson.Field()
    lesson_delete = DeleteLesson.Field()
