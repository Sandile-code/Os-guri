from database import conectar



conexao = conectar()
cursor = conexao.cursor()

cursor.execute("SELECT * FROM alunos")
resultados = cursor.fetchall()

for aluno in resultados:
    print(aluno)

cursor.close()
conexao.close()

