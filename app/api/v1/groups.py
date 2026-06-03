# Endpoints da API de Grupos.
# 
# Fornece API RESTful para gerenciar grupos com operações CRUD completas:
# - GET /groups - Listar todos os grupos (com paginação)
# - POST /groups - Criar um novo grupo
# - GET /groups/{id} - Obter um grupo específico
# - PATCH /groups/{id} - Atualizar parcialmente um grupo
# - DELETE /groups/{id} - Deletar um grupo

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.group import GroupCreate, GroupRead, GroupUpdate
from app.services.group_service import GroupService

router = APIRouter(prefix="/groups", tags=["groups"])


def get_group_service(db: Session = Depends(get_db)) -> GroupService:
    # Factory de Injeção de Dependência para GroupService.
    # 
    # Implementa o PID (Princípio de Inversão de Dependência) fornecendo
    # instâncias de GroupService para os manipuladores de rota.
    # 
    # Args:
    #     db: Sessão do banco de dados da dependência get_db
    # 
    # Returns:
    #     Instância de GroupService configurada com a sessão do banco
    return GroupService(db)


@router.get(
    "/",
    response_model=list[GroupRead],
    summary="Listar todos os grupos",
    description="Recuperar uma lista paginada de todos os grupos.",
)
def list_groups(
    skip: int = 0,
    limit: int = 100,
    service: GroupService = Depends(get_group_service),
) -> list[GroupRead]:
    # Listar todos os grupos com paginação opcional.
    # 
    # Args:
    #     skip: Número de registros a pular (padrão: 0)
    #     limit: Número máximo de registros a retornar (padrão: 100)
    #     service: Instância de GroupService (injetada)
    # 
    # Returns:
    #     Lista de objetos GroupRead
    return service.list_groups(skip=skip, limit=limit)


@router.post(
    "/",
    response_model=GroupRead,
    status_code=status.HTTP_201_CREATED,
    summary="Criar um novo grupo",
    description="Criar um novo grupo com os dados fornecidos.",
)
def create_group(
    group_in: GroupCreate,
    service: GroupService = Depends(get_group_service),
) -> GroupRead:
    # Criar um novo grupo.
    # 
    # Args:
    #     group_in: Schema GroupCreate com dados do grupo
    #     service: Instância de GroupService (injetada)
    # 
    # Returns:
    #     Objeto GroupRead criado com ID gerado e timestamps
    return service.create_group(group_in)


@router.get(
    "/{group_id}",
    response_model=GroupRead,
    summary="Obter um grupo específico",
    description="Recuperar um grupo pelo seu ID.",
)
def get_group(
    group_id: int,
    service: GroupService = Depends(get_group_service),
) -> GroupRead:
    # Obter um grupo específico pelo ID.
    # 
    # Args:
    #     group_id: O ID do grupo a recuperar
    #     service: Instância de GroupService (injetada)
    # 
    # Returns:
    #     Objeto GroupRead
    # 
    # Raises:
    #     HTTPException: 404 Não Encontrado se o grupo não existe
    return service.get_group_or_404(group_id)


@router.patch(
    "/{group_id}",
    response_model=GroupRead,
    summary="Atualizar um grupo",
    description="Atualizar parcialmente um grupo. Apenas campos fornecidos são atualizados.",
)
def update_group(
    group_id: int,
    group_in: GroupUpdate,
    service: GroupService = Depends(get_group_service),
) -> GroupRead:
    # Atualizar um grupo (atualização parcial).
    # 
    # Apenas campos fornecidos no corpo da requisição serão atualizados.
    # Campos omitidos são deixados inalterados.
    # 
    # Args:
    #     group_id: O ID do grupo a atualizar
    #     group_in: Schema GroupUpdate com campos a atualizar
    #     service: Instância de GroupService (injetada)
    # 
    # Returns:
    #     Objeto GroupRead atualizado
    # 
    # Raises:
    #     HTTPException: 404 Não Encontrado se o grupo não existe
    return service.update_group(group_id, group_in)


@router.delete(
    "/{group_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Deletar um grupo",
    description="Deletar um grupo pelo seu ID.",
)
def delete_group(
    group_id: int,
    service: GroupService = Depends(get_group_service),
) -> None:
    # Deletar um grupo.
    # 
    # Args:
    #     group_id: O ID do grupo a deletar
    #     service: Instância de GroupService (injetada)
    # 
    # Raises:
    #     HTTPException: 404 Não Encontrado se o grupo não existe
    service.delete_group(group_id)

