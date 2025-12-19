import graphene
from graphene_django import DjangoObjectType
from app.schema import *


schema = graphene.Schema(query=Query, mutation=Mutation)