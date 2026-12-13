# Projeto Final — DevOps
### Kubernetes e CI/CD

## Objetivo

Implementei uma aplicação TodoList utilizando Docker, Kubernetes e GitHub Actions, com integração a um banco de dados PostgreSQL e automação da construção e publicação da imagem Docker.

## Tecnologias utilizadas

- Docker
- Kubernetes
- PostgreSQL
- Terraform
- Ansible
- GitHub Actions
- Docker Hub
- Python e FastAPI

## Infraestrutura

Desenvolvi arquivos Terraform para provisionar três instâncias EC2 na AWS e arquivos Ansible para instalar e configurar o MicroK8s nos nós do cluster.

Entretanto, optei por não provisionar a infraestrutura AWS para evitar custos e devido a erros recorrentes na aplicação. Como alternativa, utilizei o Kubernetes do Docker Desktop para executar e testar a aplicação localmente.

O ambiente local possui um único nó Kubernetes, diferente da arquitetura de três nós prevista originalmente.

## Aplicação Kubernetes

Executei a aplicação TodoList no Kubernetes com os seguintes recursos:

- Deployment da aplicação com três réplicas.
- Deployment do PostgreSQL.
- Service para comunicação com o banco de dados.
- Service NodePort para acesso à aplicação.
- PersistentVolumeClaim para armazenamento.
- ConfigMap e Secret para configuração.
- Job para inicialização do banco de dados.

## Pipeline CI/CD

Configurei um workflow no GitHub Actions para:

1. Baixar o código do repositório.
2. Configurar o Docker Buildx.
3. Realizar login no Docker Hub.
4. Construir a imagem Docker.
5. Publicar a imagem no Docker Hub.

Executei o pipeline com sucesso após enviar alterações à branch `main`.

Realizei manualmente a atualização da aplicação no Kubernetes local, pois o ambiente não está diretamente disponível para o runner hospedado do GitHub Actions.

## Testes e evidências

Executei e testei a aplicação no navegador. Também verifiquei os Pods, Deployments, Services, PersistentVolumeClaim e Job de migração.

**Verificação dos recursos Kubernetes:**

![Verificação Kubernetes](evidencias/prova-1-kubectl-get.png)

**Encaminhamento de porta para acesso local:**

![Port Forward](evidencias/prova-2-port-forward.png)

**Aplicação TodoList:**

![TodoList no navegador](evidencias/prova-3-todolist-navegador.png)

## Conclusão

Adaptei o ambiente de execução da atividade e utilizei o Kubernetes local do Docker Desktop em vez de provisionar a infraestrutura na AWS.

Com essa alternativa, consegui executar a aplicação, validar seus recursos no Kubernetes e demonstrar a construção e publicação automatizada da imagem Docker pelo GitHub Actions.

Desenvolvi os arquivos de infraestrutura com Terraform e Ansible, mas não executei o provisionamento nem a configuração em instâncias AWS reais.