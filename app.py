import streamlit as st

st.set_page_config(
    page_title="Catequese Completa - Arquidiocese de Sorocaba",
    page_icon="✝️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CATEQUESE PARÓQUIA ROSA MÍSTICA - SOROCABA SP
# ============================================================

conteudo = {
    "Pré-Catequese (5 a 8 anos)": {
        "Objetivo": "Levar a criança a compreender que Deus é um Pai cheio de amor, despertar amor à Igreja, aos sacerdotes, aos santos e aos irmãos, especialmente os mais pobres e doentes.",
        "Temas": {
            "1. Deus é um Pai cheio de amor por nós": {
                "explicacao": "E aí, galera! Deus não é um juiz bravo. Ele é um Pai que te ama do jeito que você é, sem condição. Ele te conhece pelo nome e nunca desiste de você.",
                "leituras": ["Is 43,1-4", "Jr 31,3", "1 Jo 4,19"],
                "quiz": [
                    {"pergunta": "Como Deus nos ama?", "opcoes": ["Só quando somos bonzinhos", "Sempre e sem condições", "Só na catequese", "Só se a gente rezar"], "resposta": 1},
                    {"pergunta": "Deus conhece nosso nome?", "opcoes": ["Não", "Sim", "Só o nome dos santos", "Só o nome dos padres"], "resposta": 1},
                    {"pergunta": "O amor de Deus tem fim?", "opcoes": ["Sim", "Não", "Só até crescermos", "Depende"], "resposta": 1},
                    {"pergunta": "Qual livro fala que Deus nos chama pelo nome?", "opcoes": ["Gênesis", "Isaías", "Apocalipse", "Atos"], "resposta": 1},
                    {"pergunta": "O que devemos fazer com o amor de Deus?", "opcoes": ["Guardar só pra nós", "Compartilhar", "Esquecer", "Usar só na Missa"], "resposta": 1}
                ],
                "atividade": "Desenhe Deus como um Pai que te abraça e escreva uma frase agradecendo o amor d’Ele.",
                "bibliografia": "CIC 218-221 | Diretório da Catequese de Sorocaba – Pré-Catequese | Bíblia Pastoral"
            },
            "2. A obra da criação": {
                "explicacao": "Deus criou tudo do nada: o sol, a lua, as plantas, os animais e você! Tudo isso é presente d’Ele. Por isso precisamos cuidar da natureza.",
                "leituras": ["Gn 1,1-25", "Sl 104", "Rm 1,20"],
                "quiz": [
                    {"pergunta": "Deus criou o mundo...", "opcoes": ["Com coisas que já existiam", "Do nada", "Pedindo ajuda", "Copiando"], "resposta": 1},
                    {"pergunta": "Qual livro conta a criação?", "opcoes": ["Êxodo", "Gênesis", "Salmos", "João"], "resposta": 1},
                    {"pergunta": "Cuidar da natureza é...", "opcoes": ["Opcional", "Forma de agradecer a Deus", "Só coisa de adulto", "Não tem a ver com a fé"], "resposta": 1},
                    {"pergunta": "Deus viu que a criação era...", "opcoes": ["Mais ou menos", "Boa", "Ruim", "Estranha"], "resposta": 1},
                    {"pergunta": "Podemos conhecer um pouco de Deus pela criação?", "opcoes": ["Não", "Sim, pela razão", "Só os cientistas", "Só os padres"], "resposta": 1}
                ],
                "atividade": "Faça um desenho da criação e circule as coisas que você mais gosta. Agradeça a Deus por elas.",
                "bibliografia": "CIC 279-301 | Diretório – Pré-Catequese | Bíblia Pastoral"
            },
            "3. A natureza, obra-prima de Deus, deve ser protegida por nós": {
                "explicacao": "A natureza é a obra-prima de Deus. Cuidar dela é uma forma de cuidar da casa que o Pai nos deu.",
                "leituras": ["Gn 1,28-31", "Sl 8", "Sl 104"],
                "quiz": [
                    {"pergunta": "Cuidar da natureza é...", "opcoes": ["Opcional", "Dever de quem ama a Deus", "Só dos adultos", "Só dos governos"], "resposta": 1},
                    {"pergunta": "Deus deu a natureza para...", "opcoes": ["Destruirmos", "Cuidarmos e usarmos com responsabilidade", "Só olharmos", "Nada"], "resposta": 1},
                    {"pergunta": "Jogar lixo no chão é...", "opcoes": ["Normal", "Desrespeito à criação de Deus", "Só feio", "Não tem problema"], "resposta": 1},
                    {"pergunta": "Qual Salmo fala da beleza da criação?", "opcoes": ["Salmo 23", "Salmo 104", "Salmo 150", "Salmo 1"], "resposta": 1},
                    {"pergunta": "Cuidar da água e das árvores é...", "opcoes": ["Coisa de ecologista", "Ação de fé", "Desnecessário", "Só na escola"], "resposta": 1}
                ],
                "atividade": "Plante uma semente ou cuide de uma plantinha durante a semana e conte para a turma.",
                "bibliografia": "CIC 2415-2418 | Diretório – Pré-Catequese | Bíblia Pastoral"
            },
            "4. A história de Adão e Eva": {
                "explicacao": "Adão e Eva foram os primeiros seres humanos. Deus os criou para serem felizes e amigos d’Ele.",
                "leituras": ["Gn 2,4-25"],
                "quiz": [
                    {"pergunta": "Quem foram os primeiros seres humanos?", "opcoes": ["Caim e Abel", "Adão e Eva", "Noé", "Abraão"], "resposta": 1},
                    {"pergunta": "Deus criou o homem e a mulher...", "opcoes": ["Iguais em dignidade", "Diferentes em valor", "Só o homem", "Só a mulher"], "resposta": 0},
                    {"pergunta": "Onde Deus colocou Adão e Eva?", "opcoes": ["No deserto", "No Jardim do Éden", "Na cidade", "No mar"], "resposta": 1},
                    {"pergunta": "Deus viu que não era bom o homem ficar...", "opcoes": ["Trabalhando", "Sozinho", "Dormindo", "Comendo"], "resposta": 1},
                    {"pergunta": "A mulher foi criada como...", "opcoes": ["Empregada", "Companheira", "Inimiga", "Deusa"], "resposta": 1}
                ],
                "atividade": "Desenhe Adão e Eva no Jardim e escreva: 'Deus nos criou para sermos felizes'.",
                "bibliografia": "CIC 355-373 | Diretório – Pré-Catequese | Bíblia Pastoral"
            },
            "5. Todos são amados por Deus": {
                "explicacao": "Deus ama todas as pessoas: ricas, pobres, de todas as cores e lugares. Ninguém fica de fora do amor d’Ele.",
                "leituras": ["Lc 15,1-7", "At 10,34-35"],
                "quiz": [
                    {"pergunta": "Deus ama...", "opcoes": ["Só os católicos", "Todas as pessoas", "Só os ricos", "Só as crianças"], "resposta": 1},
                    {"pergunta": "Tem alguém que Deus não ama?", "opcoes": ["Sim", "Não", "Só os maus", "Só os adultos"], "resposta": 1},
                    {"pergunta": "O próximo é...", "opcoes": ["Inimigo", "Irmão", "Estranho", "Rival"], "resposta": 1},
                    {"pergunta": "Deus faz distinção de pessoas?", "opcoes": ["Sim", "Não", "Às vezes", "Só na Igreja"], "resposta": 1},
                    {"pergunta": "O que devemos fazer com quem é diferente de nós?", "opcoes": ["Evitar", "Amar e respeitar", "Criticar", "Ignorar"], "resposta": 1}
                ],
                "atividade": "Faça um cartão para alguém que está sozinho ou triste na sua escola ou bairro.",
                "bibliografia": "CIC 1934-1938 | Diretório – Pré-Catequese | Bíblia Pastoral"
            },
            # Temas adicionais da Pré-Catequese (estrutura pronta)
            "6. A família": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Ef 5,21-33", "Col 3,18-21"], "quiz": [], "atividade": "Converse com seus pais sobre o amor de Deus na família.", "bibliografia": "CIC 2201-2233 | Diretório – Pré-Catequese"},
            "7. A Igreja": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Mt 16,18", "At 2,42-47"], "quiz": [], "atividade": "Desenhe a sua igreja e escreva o que mais gosta nela.", "bibliografia": "CIC 748-810 | Diretório – Pré-Catequese"},
            "8. Os anjos": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Sl 91,11", "Mt 18,10"], "quiz": [], "atividade": "Reze ao seu Anjo da Guarda todos os dias desta semana.", "bibliografia": "CIC 328-336 | Diretório – Pré-Catequese"},
            "9. O Sinal da Cruz": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Mt 28,19"], "quiz": [], "atividade": "Pratique fazer o Sinal da Cruz com atenção e respeito.", "bibliografia": "CIC 2157 | Diretório – Pré-Catequese"},
            "10. A oração": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Mt 6,5-13", "Lc 11,1-4"], "quiz": [], "atividade": "Reze o Pai-Nosso devagar, prestando atenção em cada pedido.", "bibliografia": "CIC 2558-2565 | Diretório – Pré-Catequese"}
        }
    },
    "Eucaristia": {
        "1ª Fase (9 anos)": {
            "Objetivo": "Primeiro anúncio: Deus é um Pai cheio de amor. Recebimento da Bíblia. Trabalho forte sobre a criação, anjos e o Pai-Nosso.",
            "Temas": {
                "1. O amor de Deus por nós (pessoal, eterno e incondicional)": {
                    "explicacao": "Deus te ama de três jeitos especiais: de forma pessoal (Ele te conhece pelo nome), eterna (nunca acaba) e incondicional (não depende do que você faz).",
                    "leituras": ["Is 43,1-4", "Jr 31,3", "1 Jo 4,19", "Rm 8,38-39"],
                    "quiz": [
                        {"pergunta": "O amor de Deus é...", "opcoes": ["Condicional", "Incondicional", "Temporário", "Só para santos"], "resposta": 1},
                        {"pergunta": "Deus nos conhece pelo...", "opcoes": ["Apelido", "Nome", "Número", "RG"], "resposta": 1},
                        {"pergunta": "Nada pode nos separar do amor de Deus?", "opcoes": ["Falso", "Verdadeiro", "Só o pecado", "Só a morte"], "resposta": 1},
                        {"pergunta": "Qual texto fala do amor eterno de Deus?", "opcoes": ["Jr 31,3", "Gn 1", "Ex 20", "Sl 23"], "resposta": 0},
                        {"pergunta": "O primeiro anúncio da catequese é...", "opcoes": ["Deus é juiz", "Deus é um Pai cheio de amor", "Deus é distante", "Deus é bravo"], "resposta": 1}
                    ],
                    "atividade": "Escreva 3 momentos em que você sentiu o amor de Deus e agradeça em oração.",
                    "bibliografia": "CIC 218-221 | Diretório – 1ª Fase Eucaristia | Bíblia Pastoral"
                },
                "2. Quem é Deus?": {
                    "explicacao": "Deus é o único, eterno, onipotente, onipresente e onisciente. Ele é ternura e compaixão.",
                    "leituras": ["Ex 34,5-6", "Is 45,5", "Sl 139", "Hb 4,13"],
                    "quiz": [
                        {"pergunta": "Deus é...", "opcoes": ["Vários deuses", "O único Deus", "Uma força", "Um anjo"], "resposta": 1},
                        {"pergunta": "Onipotente significa...", "opcoes": ["Sabe tudo", "Pode tudo", "Está em todo lugar", "É eterno"], "resposta": 1},
                        {"pergunta": "Onipresente significa...", "opcoes": ["Pode tudo", "Está em todo lugar", "Sabe tudo", "É eterno"], "resposta": 1},
                        {"pergunta": "Onisciente significa...", "opcoes": ["Pode tudo", "Está em todo lugar", "Sabe tudo", "É eterno"], "resposta": 2},
                        {"pergunta": "Deus é ternura e...", "opcoes": ["Raiva", "Compaixão", "Indiferença", "Orgulho"], "resposta": 1}
                    ],
                    "atividade": "Escreva no caderno as palavras: Onipotente, Onipresente e Onisciente e explique com suas palavras.",
                    "bibliografia": "CIC 200-274 | Diretório – 1ª Fase Eucaristia | Bíblia Pastoral"
                },
                "3. A criação": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Gn 1"], "quiz": [], "atividade": "Agradeça a Deus por 5 coisas da criação.", "bibliografia": "CIC 279-301"},
                "4. Os anjos": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Sl 91"], "quiz": [], "atividade": "Reze ao Anjo da Guarda.", "bibliografia": "CIC 328-336"},
                "5. A Bíblia - Palavra de Deus": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["2 Tm 3,16"], "quiz": [], "atividade": "Leia um trecho da Bíblia com atenção.", "bibliografia": "CIC 101-141"}
            }
        },
        "2ª Fase (10 anos)": {
            "Objetivo": "Anunciar o pecado e suas consequências. Preparação para a Primeira Confissão. História do povo de Israel e os Dez Mandamentos.",
            "Temas": {
                "1. A história das origens e a graça original": {
                    "explicacao": "No começo, Adão e Eva viviam em perfeita harmonia com Deus. Tinham imortalidade, não sofriam e conheciam a vontade de Deus.",
                    "leituras": ["Gn 1-2"],
                    "quiz": [
                        {"pergunta": "Antes do pecado, o ser humano tinha...", "opcoes": ["Doença", "Imortalidade", "Medo", "Vergonha"], "resposta": 1},
                        {"pergunta": "A graça original incluía...", "opcoes": ["Só a inteligência", "Imortalidade, impassibilidade e integridade", "Só a força", "Nada especial"], "resposta": 1},
                        {"pergunta": "Deus criou o homem e a mulher...", "opcoes": ["Em pecado", "Em santidade original", "Iguais aos animais", "Para sofrer"], "resposta": 1},
                        {"pergunta": "A harmonia original foi quebrada pelo...", "opcoes": ["Trabalho", "Pecado", "Casamento", "Nascimento"], "resposta": 1},
                        {"pergunta": "Deus abandonou a humanidade depois do pecado?", "opcoes": ["Sim", "Não", "Quase", "Depende"], "resposta": 1}
                    ],
                    "atividade": "Desenhe o Jardim do Éden e escreva: 'Deus nos criou para sermos felizes com Ele'.",
                    "bibliografia": "CIC 355-412 | Diretório – 2ª Fase Eucaristia | Bíblia Pastoral"
                },
                "2. O pecado original": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Gn 3"], "quiz": [], "atividade": "Pense em situações em que você disse 'não' a Deus e peça perdão.", "bibliografia": "CIC 385-412"},
                "3. Os Dez Mandamentos": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Ex 20"], "quiz": [], "atividade": "Escreva os Dez Mandamentos e destaque o que mais precisa viver.", "bibliografia": "CIC 2052-2082"}
            }
        },
        "3ª Fase (11 anos)": {
            "Objetivo": "Anunciar Jesus Salvador e Senhor. Preparação intensa para a Primeira Comunhão. Credo, Maria e Eucaristia.",
            "Temas": {
                "1. O mistério da Encarnação": {
                    "explicacao": "Deus se fez homem em Jesus Cristo. O Verbo se fez carne e habitou entre nós. Isso é o maior ato de amor da história!",
                    "leituras": ["Jo 1,1-18", "Lc 1,26-38", "Fl 2,6-11"],
                    "quiz": [
                        {"pergunta": "Encarnação significa...", "opcoes": ["Deus se fez homem", "Jesus virou anjo", "Maria virou Deus", "Nada especial"], "resposta": 0},
                        {"pergunta": "Quem é o Verbo que se fez carne?", "opcoes": ["João", "Jesus", "Pedro", "Paulo"], "resposta": 1},
                        {"pergunta": "Jesus é...", "opcoes": ["Só homem", "Só Deus", "Verdadeiro Deus e verdadeiro Homem", "Um profeta qualquer"], "resposta": 2},
                        {"pergunta": "Quem vê o Filho, vê...", "opcoes": ["O Espírito", "O Pai", "Os anjos", "Os santos"], "resposta": 1},
                        {"pergunta": "A Encarnação aconteceu no seio de...", "opcoes": ["Isabel", "Maria", "Ana", "Sara"], "resposta": 1}
                    ],
                    "atividade": "Reze o Angelus ou a Ave-Maria meditando o mistério da Encarnação.",
                    "bibliografia": "CIC 456-483 | Diretório – 3ª Fase Eucaristia | Bíblia Pastoral"
                },
                "2. Jesus verdadeiro Deus e verdadeiro Homem": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Jo 1,14", "Fl 2,6-11"], "quiz": [], "atividade": "Escreva o que significa Jesus ser verdadeiro Deus e verdadeiro Homem.", "bibliografia": "CIC 464-469"},
                "3. A Eucaristia - Presença real de Jesus": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Jo 6", "1 Cor 11,23-26"], "quiz": [], "atividade": "Participe da Missa prestando muita atenção na consagração.", "bibliografia": "CIC 1373-1381"}
            }
        }
    },
    "Crisma": {
        "1ª Fase - Perseverança (12 anos)": {
            "Objetivo": "Vivência comunitária, cidadania, relacionamentos, sexualidade, vocação e missão.",
            "Temas": {
                "1. Cultura atual: individualismo, subjetivismo e relativismo": {
                    "explicacao": "Hoje muita gente pensa que a verdade é 'cada um tem a sua'. Mas Jesus é o Caminho, a Verdade e a Vida. A verdade não muda conforme a moda.",
                    "leituras": ["Jo 14,6"],
                    "quiz": [
                        {"pergunta": "Relativismo significa...", "opcoes": ["A verdade é absoluta", "Cada um tem sua verdade", "Só a Igreja tem razão", "Não existe verdade"], "resposta": 1},
                        {"pergunta": "Jesus disse que Ele é...", "opcoes": ["Um caminho", "O Caminho, a Verdade e a Vida", "Uma opinião", "Uma religião"], "resposta": 1},
                        {"pergunta": "Individualismo exagerado pode...", "opcoes": ["Ajudar a comunidade", "Afastar as pessoas umas das outras", "Fortalecer a família", "Nada"], "resposta": 1},
                        {"pergunta": "A verdade católica é...", "opcoes": ["Uma opinião", "Revelada por Deus", "Inventada pelos padres", "Mudável"], "resposta": 1},
                        {"pergunta": "O que devemos buscar?", "opcoes": ["Só o que nos agrada", "A verdade que vem de Deus", "O que a maioria acha", "O que é fácil"], "resposta": 1}
                    ],
                    "atividade": "Converse em grupo: 'Existe verdade absoluta ou cada um tem a sua?' Escreva sua conclusão.",
                    "bibliografia": "CIC 2464-2503 | Diretório – 1ª Fase Crisma | Bíblia Pastoral"
                },
                "2. Sexualidade humana e castidade": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["1 Cor 6,19-20", "Mt 5,27-28"], "quiz": [], "atividade": "Reflita: Como posso viver a castidade no meu dia a dia?", "bibliografia": "CIC 2331-2400"},
                "3. Vocação e missão": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Jr 1,4-10", "Mt 28,19-20"], "quiz": [], "atividade": "Escreva: O que Deus pode estar me chamando a fazer?", "bibliografia": "CIC 897-913"}
            }
        },
        "2ª Fase (13 anos)": {
            "Objetivo": "Aprofundamento doutrinal: Igreja, 7 Sacramentos, Escatologia, Anjos, Trindade.",
            "Temas": {
                "1. Quem é Deus? (revisão aprofundada)": {
                    "explicacao": "Deus é Uno e Trino: Pai, Filho e Espírito Santo. Três Pessoas distintas e um só Deus.",
                    "leituras": ["Mt 28,19", "2 Cor 13,13"],
                    "quiz": [
                        {"pergunta": "Deus é...", "opcoes": ["Uma Pessoa", "Três Pessoas e um só Deus", "Três deuses", "Uma força"], "resposta": 1},
                        {"pergunta": "A Santíssima Trindade é...", "opcoes": ["Pai, Filho e Espírito Santo", "Jesus, Maria e José", "Pai, Mãe e Filho", "Só o Pai"], "resposta": 0},
                        {"pergunta": "Podemos entender totalmente a Trindade?", "opcoes": ["Sim", "Não, é mistério", "Só os teólogos", "Só no céu"], "resposta": 1},
                        {"pergunta": "Quem nos revelou a Trindade?", "opcoes": ["Moisés", "Jesus", "Abraão", "Davi"], "resposta": 1},
                        {"pergunta": "O Espírito Santo é...", "opcoes": ["Uma força", "A terceira Pessoa da Trindade", "Um anjo", "Só um símbolo"], "resposta": 1}
                    ],
                    "atividade": "Desenhe um triângulo equilátero e escreva em cada lado: Pai, Filho e Espírito Santo. No centro: Um só Deus.",
                    "bibliografia": "CIC 232-267 | Diretório – 2ª Fase Crisma | Bíblia Pastoral"
                },
                "2. Os sete sacramentos": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["CIC 1210"], "quiz": [], "atividade": "Liste os 7 sacramentos e diga qual você já recebeu.", "bibliografia": "CIC 1210-1666"},
                "3. A Igreja": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Mt 16,18", "Ef 1,22-23"], "quiz": [], "atividade": "O que significa ser membro da Igreja?", "bibliografia": "CIC 748-945"}
            }
        },
        "3ª Fase (14-15 anos)": {
            "Objetivo": "Espírito Santo, dons, virtudes, opção definitiva por Jesus e preparação imediata para a Crisma.",
            "Temas": {
                "1. O Espírito Santo": {
                    "explicacao": "O Espírito Santo é a terceira Pessoa da Trindade. Ele é o Amor de Deus derramado em nossos corações. Na Crisma Ele nos dá força especial para sermos testemunhas de Jesus.",
                    "leituras": ["At 2,1-4", "Jo 14,15-26", "1 Cor 12", "Gl 5,22-23"],
                    "quiz": [
                        {"pergunta": "O Espírito Santo é...", "opcoes": ["Uma força", "A terceira Pessoa da Trindade", "Um anjo", "Só um símbolo"], "resposta": 1},
                        {"pergunta": "Quantos são os dons do Espírito Santo?", "opcoes": ["5", "7", "9", "12"], "resposta": 1},
                        {"pergunta": "O Espírito Santo desceu com força em...", "opcoes": ["Natal", "Pentecostes", "Páscoa", "Ascensão"], "resposta": 1},
                        {"pergunta": "O principal efeito da Crisma é...", "opcoes": ["Ficar mais velho", "Receber força do Espírito para testemunhar", "Ganhar presente", "Terminar a catequese"], "resposta": 1},
                        {"pergunta": "Os frutos do Espírito incluem...", "opcoes": ["Raiva e inveja", "Amor, alegria, paz...", "Preguiça", "Orgulho"], "resposta": 1}
                    ],
                    "atividade": "Reze todos os dias desta semana: 'Vinde Espírito Santo' e peça o dom que você mais precisa.",
                    "bibliografia": "CIC 683-747 e 1830-1832 | Diretório – 3ª Fase Crisma | Bíblia Pastoral"
                },
                "2. Os dons do Espírito Santo": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["Is 11,1-3"], "quiz": [], "atividade": "Escolha um dom do Espírito Santo e peça a Deus que o fortaleça em você.", "bibliografia": "CIC 1830-1832"},
                "3. A Crisma - Sacramento": {"explicacao": "Conteúdo em desenvolvimento. Em breve estará completo.", "leituras": ["At 8,14-17"], "quiz": [], "atividade": "Prepare-se com seriedade para receber o Sacramento da Confirmação.", "bibliografia": "CIC 1285-1321"}
            }
        }
    }
}

# ============================================================
# INTERFACE DO APLICATIVO
# ============================================================

st.title("✝️ Catequese Completa – Arquidiocese de Sorocaba")
st.markdown("**Na alegria de crer e comunicar a fé!**")
st.markdown("Todos os temas do Diretório da Catequese 2016 organizados para você.")

st.sidebar.title("Navegação Principal")
fase = st.sidebar.selectbox(
    "Escolha a fase:",
    ["Início", "Pré-Catequese (5 a 8 anos)", "Eucaristia", "Crisma", "Sobre o App"]
)

if fase == "Início":
    st.header("Bem-vindo(a) à Catequese da Arquidiocese de Sorocaba!")
    st.markdown("""
    Este aplicativo contém os temas do Diretório da Catequese de 2016, separados por fases e subfases.
    
    Use o menu lateral para navegar.
    
    Cada tema possui:
    - Explicação em linguagem jovem e clara
    - Leituras bíblicas
    - Quiz com 5 perguntas
    - Atividade prática
    - Bibliografia (CIC + Diretório + Bíblia)
    """)
    st.success("Fonte oficial: Diretório da Catequese da Arquidiocese de Sorocaba – 2015/2016")

elif fase == "Sobre o App":
    st.header("Sobre este aplicativo")
    st.markdown("""
    - Feito especialmente para os jovens e catequizandos de Sorocaba  
    - Baseado no Diretório oficial + Catecismo da Igreja Católica + Bíblia  
    - Linguagem informal e acessível  
    - Pronto para ser expandido pela equipe de catequese  
    """)

elif fase == "Pré-Catequese (5 a 8 anos)":
    st.header("Pré-Catequese (5 a 8 anos)")
    st.write(conteudo["Pré-Catequese (5 a 8 anos)"]["Objetivo"])
    
    tema_escolhido = st.selectbox("Escolha o tema:", list(conteudo["Pré-Catequese (5 a 8 anos)"]["Temas"].keys()))
    dados = conteudo["Pré-Catequese (5 a 8 anos)"]["Temas"][tema_escolhido]
    
    st.subheader(tema_escolhido)
    st.markdown(dados["explicacao"])
    
    if dados.get("leituras"):
        st.markdown("### 📖 Leituras Bíblicas")
        st.write(", ".join(dados["leituras"]))
    
    if dados.get("quiz"):
        st.markdown("### ✅ Quiz")
        acertos = 0
        for i, q in enumerate(dados["quiz"]):
            st.write(f"**{i+1}. {q['pergunta']}**")
            resp = st.radio("Escolha uma opção:", q["opcoes"], key=f"pre_{tema_escolhido}_{i}", index=None)
            if resp is not None:
                if q["opcoes"].index(resp) == q["resposta"]:
                    st.success("Correto!")
                    acertos += 1
                else:
                    st.error(f"Resposta correta: {q['opcoes'][q['resposta']]}")
        
        if st.button("Ver meu resultado", key="btn_pre"):
            st.balloons()
            st.write(f"Você acertou **{acertos} de 5** perguntas!")
    
    st.markdown("### 🎯 Atividade Prática")
    st.info(dados["atividade"])
    
    st.markdown("### 📚 Bibliografia")
    st.caption(dados["bibliografia"])

elif fase == "Eucaristia":
    sub = st.sidebar.selectbox("Escolha a subfase:", ["1ª Fase (9 anos)", "2ª Fase (10 anos)", "3ª Fase (11 anos)"])
    st.header(f"Eucaristia – {sub}")
    st.write(conteudo["Eucaristia"][sub]["Objetivo"])
    
    tema_escolhido = st.selectbox("Escolha o tema:", list(conteudo["Eucaristia"][sub]["Temas"].keys()))
    dados = conteudo["Eucaristia"][sub]["Temas"][tema_escolhido]
    
    st.subheader(tema_escolhido)
    st.markdown(dados["explicacao"])
    
    if dados.get("leituras"):
        st.markdown("### 📖 Leituras Bíblicas")
        st.write(", ".join(dados["leituras"]))
    
    if dados.get("quiz"):
        st.markdown("### ✅ Quiz")
        acertos = 0
        for i, q in enumerate(dados["quiz"]):
            st.write(f"**{i+1}. {q['pergunta']}**")
            resp = st.radio("Escolha uma opção:", q["opcoes"], key=f"euc_{sub}_{tema_escolhido}_{i}", index=None)
            if resp is not None:
                if q["opcoes"].index(resp) == q["resposta"]:
                    st.success("Correto!")
                    acertos += 1
                else:
                    st.error(f"Resposta correta: {q['opcoes'][q['resposta']]}")
        
        if st.button("Ver meu resultado", key=f"btn_euc_{sub}"):
            st.balloons()
            st.write(f"Você acertou **{acertos} de 5** perguntas!")
    
    st.markdown("### 🎯 Atividade Prática")
    st.info(dados["atividade"])
    
    st.markdown("### 📚 Bibliografia")
    st.caption(dados["bibliografia"])

elif fase == "Crisma":
    sub = st.sidebar.selectbox("Escolha a subfase:", ["1ª Fase - Perseverança (12 anos)", "2ª Fase (13 anos)", "3ª Fase (14-15 anos)"])
    st.header(f"Crisma – {sub}")
    st.write(conteudo["Crisma"][sub]["Objetivo"])
    
    tema_escolhido = st.selectbox("Escolha o tema:", list(conteudo["Crisma"][sub]["Temas"].keys()))
    dados = conteudo["Crisma"][sub]["Temas"][tema_escolhido]
    
    st.subheader(tema_escolhido)
    st.markdown(dados["explicacao"])
    
    if dados.get("leituras"):
        st.markdown("### 📖 Leituras Bíblicas")
        st.write(", ".join(dados["leituras"]))
    
    if dados.get("quiz"):
        st.markdown("### ✅ Quiz")
        acertos = 0
        for i, q in enumerate(dados["quiz"]):
            st.write(f"**{i+1}. {q['pergunta']}**")
            resp = st.radio("Escolha uma opção:", q["opcoes"], key=f"cri_{sub}_{tema_escolhido}_{i}", index=None)
            if resp is not None:
                if q["opcoes"].index(resp) == q["resposta"]:
                    st.success("Correto!")
                    acertos += 1
                else:
                    st.error(f"Resposta correta: {q['opcoes'][q['resposta']]}")
        
        if st.button("Ver meu resultado", key=f"btn_cri_{sub}"):
            st.balloons()
            st.write(f"Você acertou **{acertos} de 5** perguntas!")
    
    st.markdown("### 🎯 Atividade Prática")
    st.info(dados["atividade"])
    
    st.markdown("### 📚 Bibliografia")
    st.caption(dados["bibliografia"])

st.sidebar.markdown("---")
st.sidebar.caption("Arquidiocese de Sorocaba • Diretório 2016")
