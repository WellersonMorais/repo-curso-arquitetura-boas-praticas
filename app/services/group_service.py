from typing import Optional

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.group import Group
from app.schemas.group import GroupCreate, GroupRead, GroupUpdate


class GroupService:
    # Camada de serviço para entidade Group - manipula lógica de negócio.
    # 
    # Implementa princípios SOLID:
    # - Responsabilidade Única: Apenas lógica de negócio relacionada a Group
    # - Aberto/Fechado: Facilmente extensível para novas funcionalidades
    # - Substituição de Liskov: Contratos de método consistentes
    # - Segregação de Interface: Interface de serviço focada
    # - Inversão de Dependência: Recebe sessão do banco como dependência

    


    def __init__(self, db: Session) -> None:
        self.db = db

    def list_groups(self, skip: int = 0, limit: int = 100) -> list[Group]:
        # Recuperar todos os grupos com paginação.
        # 
        # Args:
        #     skip: Número de registros a pular (padrão: 0)
        #     limit: Número máximo de registros a retornar (padrão: 100)
        # 
        # Returns:
        #     Lista de objetos Group
        return self.db.query(Group).offset(skip).limit(limit).all()

    def get_group(self, group_id: int) -> Optional[Group]:
        # Recuperar um único grupo pelo ID.
        # 
        # Args:
        #     group_id: O ID do grupo a recuperar
        # 
        # Returns:
        #     Objeto Group ou None se não encontrado
        return self.db.query(Group).filter(Group.id == group_id).first()

    def get_group_or_404(self, group_id: int) -> Group:
        # Recuperar um grupo pelo ID ou lançar exceção 404.
        # 
        # Args:
        #     group_id: O ID do grupo a recuperar
        # 
        # Returns:
        #     Objeto Group
        # 
        # Raises:
        #     HTTPException: 404 Não Encontrado se o grupo não existe
        group = self.get_group(group_id)
        if not group:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Grupo com id {group_id} não encontrado",
            )
        return group

    def create_group(self, group_in: GroupCreate) -> Group:
        # Criar um novo grupo.
        # 
        # Args:
        #     group_in: Schema GroupCreate com dados do grupo
        # 
        # Returns:
        #     Objeto Group criado
        group = Group(
            name=group_in.name,
            description=group_in.description,
        )
        self.db.add(group)
        self.db.commit()
        self.db.refresh(group)
        return group

    def update_group(self, group_id: int, group_in: GroupUpdate) -> Group:
        # Atualizar um grupo (atualização parcial - apenas campos fornecidos são atualizados).
        # 
        # Args:
        #     group_id: O ID do grupo a atualizar
        #     group_in: Schema GroupUpdate com campos a atualizar
        # 
        # Returns:
        #     Objeto Group atualizado
        # 
        # Raises:
        #     HTTPException: 404 Não Encontrado se o grupo não existe
        group = self.get_group_or_404(group_id)
        
        # Atualizar apenas os campos fornecidos
        if group_in.name is not None:
            group.name = group_in.name
        if group_in.description is not None:
            group.description = group_in.description
            
        self.db.add(group)
        self.db.commit()
        self.db.refresh(group)
        return group

    def delete_group(self, group_id: int) -> None:
        # Deletar um grupo pelo ID.
        # 
        # Args:
        #     group_id: O ID do grupo a deletar
        # 
        # Raises:
        #     HTTPException: 404 Não Encontrado se o grupo não existe
        group = self.get_group_or_404(group_id)
        self.db.delete(group)
        self.db.commit()
