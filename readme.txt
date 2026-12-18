1 - E - Mesmo que não altere a coluna no banco de dados diretamente, os validadores são uma regra que deve ser aplicada ao campo do model, com isso, eles geram uma migração para que seja aplicada e passe a funcionar. O Admin.py está herdando todos os campos do model, então se aconteceu alguma alteração no model, ela é refletida no admin também.


2 - E - Evita ataques de falsas solicitações. Se for enviado se ele, o servidor não aceita a requisição e lança um erro 403 Forbidden

4 - E - Para evitar exclusões que não deveriam acontecer, o django agora exige que o delete seja feito por POST com confirmação de exclusão antes.

5 - H  
i - Porque o usuário ainda pode conseguir a rota para editar e excluir algo. Se conseguir, ele pode efetuar as operações.
