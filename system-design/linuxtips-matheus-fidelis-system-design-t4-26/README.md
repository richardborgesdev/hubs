# system design t4 | linuxtips | 2026
- [https://linuxtips.io/descomplicando-o-system-design/](https://linuxtips.io/descomplicando-o-system-design/)
- instructor: Matheus Fidelis

## módulo 0: comece por aqui & aulas ao vivo anteriores
0. comece por aqui! - aula introdutória

## módulo 1: fundamentos e protocolos de rede
1. introdução a protocolos
2. introdução ao modelo de camada osi (open system interconnection)
3. ip, ipva4, e ipv6
4. protocolo tcp e udp
5. ssl e tls
6. dns (domain name service)
7. dhcp (dynamic host configuration protocol)
8. http/1.*, http/2 e http/3
9. tempo de resposta
10. artigo

## módulo 2: storage, raid e i/o
11. storage em arquitetura de sistemas
12. throughput, bandwidth, iops
13. direct-attached storage
14. network-attached storage
15. block storage
16. file storage
17. object storage
18. raid 0 (stripping)
19. raid 1 (mirroring)
20. raid 5 (striping com paridade distribuida)
21. raid 6 (striping com dupla paridade)
22. raid 10 (raid 0+1)
23. resumo e comparativos de raid

## módulo 3: teorema cap, acid, base e pacelc
24. teorema cap
25. modelo acid - atomicity, consistency, isolation, durability
26. basic availability, soft-state, eventual consistency
27. componentes do cap
28. combinações do modelo cap - (cp, ap, ca)
29. críticas modernas ao modelo cap
30. teorema pacelc
31. artigo pacelc
32. artigo da aula

## módulo 4: databases, modelos de dados e indexação
33. o que são banco de dados?
34. tipos de banco de dados
35. niveis de consistência
36. modelos orientados a tuplas (row-oriented)
37. modelos orientados a documentos (document-oriented)
38. modelos colunares (column-oriented)
39. modelos chave-valor (key-value)
40. modelo de grafos
41. page size e indexção colunar
42. lsm-trees (log-structured merge-tree)
42. indexação b-tree (árvores b)
43. indexação por hashing
44. indices invertidos (case elsticsearch)
45. arquitetura write-intensive e read-intensive
46. artigo da aula

## módulo 5: estratégias de caching
47. introdução
48. consistência e time-to-live (ttl)
49. políticas de evicção e invalidação de cache
50. cache miss, cache hit e hit rate
51. cache em memória e cache distribuído
52. cache asside, write-through, write-behind e cdn's
53. criando uma cdn simples
54. artigo da aula

## módulo 6: microserviços, monolitos e domínios
55. introdução
56. monolitos
57. microserviços
58. domain-drive design
59. conceitos e componentes
60. lei de conway
61. case de core banking - domínios e entidades
62. case de core banking - segregação de serviços e eventos de domínio
63. artigo da aula

## módulo 7: load balancers e proxies reversos
64. balanceadores de carga, escalabilidade e healthchecks
65. load balancers vs proxies reversos
66. algoritimos de balanceamento: round robin
67. algoritimos de balanceamento: least request
68. algoritimos de balanceamento: least connection
69. algoritimos de balanceamento: least outstanding request (lor)
70. algoritimos de balanceamento: ip hash, manglev e random
71. modelo osi e load balancing (layer 4 e 7)
72. tecnologias e implementações de mercado
73. laboratório de envoy como balanceador e proxy reverso
74. artigo da aula

## módulo 8: princípios de api gateways
76. introdução aos apis gateways e problemas operacionais
77. monolitos e microserviços
78. api gateways vs load balancers
79. roteamento granular, autenticação e autorização
80. rate limiting, throttling e controles de uso (token bucket, leaky bucket)
81. 

## extra - read the papers
-

## aulas ao vivo
- system design t4
-
