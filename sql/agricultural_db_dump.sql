--
-- PostgreSQL database dump
--

\restrict lsEzSXXOB2dPlGGt4338TrPqDM62IUk9UNX32fk8RIeuZ81jdE8wRFZEGi3dbj4

-- Dumped from database version 15.19 (Homebrew)
-- Dumped by pg_dump version 15.19 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: country; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.country (
    country_id integer NOT NULL,
    country_name character varying(100) NOT NULL,
    area_code_m49 character varying(10) NOT NULL
);


--
-- Name: crop; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.crop (
    crop_id integer NOT NULL,
    crop_name character varying(100) NOT NULL,
    item_code_cpc character varying(20) NOT NULL
);


--
-- Name: data_source; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.data_source (
    source_id integer NOT NULL,
    source_name character varying(150) NOT NULL,
    source_url text,
    domain_code character varying(10),
    domain_name character varying(150)
);


--
-- Name: element; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.element (
    element_id integer NOT NULL,
    element_code character varying(20) NOT NULL,
    element_name character varying(100) NOT NULL
);


--
-- Name: observation; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.observation (
    observation_id integer NOT NULL,
    country_id integer NOT NULL,
    crop_id integer NOT NULL,
    element_id integer NOT NULL,
    source_id integer NOT NULL,
    year smallint NOT NULL,
    value numeric(18,2),
    unit character varying(20),
    flag character varying(5),
    flag_description character varying(100),
    note text,
    CONSTRAINT observation_value_check CHECK ((value >= (0)::numeric)),
    CONSTRAINT observation_year_check CHECK (((year >= 2018) AND (year <= 2024)))
);


--
-- Data for Name: country; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.country (country_id, country_name, area_code_m49) FROM stdin;
1	Brazil	076
2	China	159
3	India	356
4	United States of America	840
\.


--
-- Data for Name: crop; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.crop (crop_id, crop_name, item_code_cpc) FROM stdin;
1	Maize (corn)	0112
2	Rice	0113
3	Soya beans	0141
4	Wheat	0111
\.


--
-- Data for Name: data_source; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.data_source (source_id, source_name, source_url, domain_code, domain_name) FROM stdin;
1	FAOSTAT	https://www.fao.org/faostat/en/#data/QCL	QCL	Crops and livestock products
\.


--
-- Data for Name: element; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.element (element_id, element_code, element_name) FROM stdin;
1	5312	Area harvested
2	5412	Yield
3	5510	Production
\.


--
-- Data for Name: observation; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.observation (observation_id, country_id, crop_id, element_id, source_id, year, value, unit, flag, flag_description, note) FROM stdin;
1	1	1	1	1	2018	16126368.00	ha	A	Official value	\N
2	1	1	2	1	2018	5107.60	kg/ha	A	Official value	\N
3	1	1	3	1	2018	82366531.00	t	A	Official value	\N
4	1	1	1	1	2019	17515920.00	ha	A	Official value	\N
5	1	1	2	1	2019	5773.40	kg/ha	A	Official value	\N
6	1	1	3	1	2019	101126409.00	t	A	Official value	\N
7	1	1	1	1	2020	18258981.00	ha	A	Official value	\N
8	1	1	2	1	2020	5695.30	kg/ha	A	Official value	\N
9	1	1	3	1	2020	103990935.00	t	A	Official value	\N
10	1	1	1	1	2021	18984300.00	ha	A	Official value	\N
11	1	1	2	1	2021	4649.70	kg/ha	A	Official value	\N
12	1	1	3	1	2021	88272116.00	t	A	Official value	\N
13	1	1	1	1	2022	21066601.00	ha	A	Official value	\N
14	1	1	2	1	2022	5209.30	kg/ha	A	Official value	\N
15	1	1	3	1	2022	109741957.00	t	A	Official value	\N
16	1	1	1	1	2023	22315010.00	ha	A	Official value	\N
17	1	1	2	1	2023	5913.00	kg/ha	A	Official value	\N
18	1	1	3	1	2023	131949711.00	t	A	Official value	\N
19	1	1	1	1	2024	21186816.00	ha	A	Official value	\N
20	1	1	2	1	2024	5425.70	kg/ha	A	Official value	\N
21	1	1	3	1	2024	114953303.00	t	A	Official value	\N
22	1	2	1	1	2018	1872155.00	ha	A	Official value	\N
23	1	2	2	1	2018	6307.40	kg/ha	A	Official value	\N
24	1	2	3	1	2018	11808412.00	t	A	Official value	\N
25	1	2	1	1	2019	1710063.00	ha	A	Official value	\N
26	1	2	2	1	2019	6063.30	kg/ha	A	Official value	\N
27	1	2	3	1	2019	10368639.00	t	A	Official value	\N
28	1	2	1	1	2020	1677705.00	ha	A	Official value	\N
29	1	2	2	1	2020	6610.80	kg/ha	A	Official value	\N
30	1	2	3	1	2020	11091011.00	t	A	Official value	\N
31	1	2	1	1	2021	1689190.00	ha	A	Official value	\N
32	1	2	2	1	2021	6903.10	kg/ha	A	Official value	\N
33	1	2	3	1	2021	11660605.00	t	A	Official value	\N
34	1	2	1	1	2022	1622990.00	ha	A	Official value	\N
35	1	2	2	1	2022	6638.40	kg/ha	A	Official value	\N
36	1	2	3	1	2022	10773990.00	t	A	Official value	\N
37	1	2	1	1	2023	1482748.00	ha	A	Official value	\N
38	1	2	2	1	2023	6936.90	kg/ha	A	Official value	\N
39	1	2	3	1	2023	10285663.00	t	A	Official value	\N
40	1	2	1	1	2024	1586100.00	ha	A	Official value	\N
41	1	2	2	1	2024	6728.10	kg/ha	A	Official value	\N
42	1	2	3	1	2024	10671490.00	t	A	Official value	\N
43	1	3	1	1	2018	34777936.00	ha	A	Official value	\N
44	1	3	2	1	2018	3390.40	kg/ha	A	Official value	\N
45	1	3	3	1	2018	117912450.00	t	A	Official value	\N
46	1	3	1	1	2019	35895207.00	ha	A	Official value	\N
47	1	3	2	1	2019	3184.70	kg/ha	A	Official value	\N
48	1	3	3	1	2019	114316829.00	t	A	Official value	\N
49	1	3	1	1	2020	37191638.00	ha	A	Official value	\N
50	1	3	2	1	2020	3275.50	kg/ha	A	Official value	\N
51	1	3	3	1	2020	121820949.00	t	A	Official value	\N
52	1	3	1	1	2021	39126269.00	ha	A	Official value	\N
53	1	3	2	1	2021	3445.20	kg/ha	A	Official value	\N
54	1	3	3	1	2021	134799179.00	t	A	Official value	\N
55	1	3	1	1	2022	41050906.00	ha	A	Official value	\N
56	1	3	2	1	2022	2954.60	kg/ha	A	Official value	\N
57	1	3	3	1	2022	121290103.00	t	A	Official value	\N
58	1	3	1	1	2023	44417552.00	ha	A	Official value	\N
59	1	3	2	1	2023	3425.30	kg/ha	A	Official value	\N
60	1	3	3	1	2023	152144238.00	t	A	Official value	\N
61	1	3	1	1	2024	45906902.00	ha	A	Official value	\N
62	1	3	2	1	2024	3147.10	kg/ha	A	Official value	\N
63	1	3	3	1	2024	144473768.00	t	A	Official value	\N
64	1	4	1	1	2018	2080204.00	ha	A	Official value	\N
65	1	4	2	1	2018	2629.20	kg/ha	A	Official value	\N
66	1	4	3	1	2018	5469236.00	t	A	Official value	\N
67	1	4	1	1	2019	2103578.00	ha	A	Official value	\N
68	1	4	2	1	2019	2657.80	kg/ha	A	Official value	\N
69	1	4	3	1	2019	5590815.00	t	A	Official value	\N
70	1	4	1	1	2020	2432603.00	ha	A	Official value	\N
71	1	4	2	1	2020	2607.90	kg/ha	A	Official value	\N
72	1	4	3	1	2020	6344079.00	t	A	Official value	\N
73	1	4	1	1	2021	2752664.00	ha	A	Official value	\N
74	1	4	2	1	2021	2862.10	kg/ha	A	Official value	\N
75	1	4	3	1	2021	7878413.00	t	A	Official value	\N
76	1	4	1	1	2022	3167112.00	ha	A	Official value	\N
77	1	4	2	1	2022	3265.80	kg/ha	A	Official value	\N
78	1	4	3	1	2022	10343182.00	t	A	Official value	\N
79	1	4	1	1	2023	3330303.00	ha	A	Official value	\N
80	1	4	2	1	2023	2321.20	kg/ha	A	Official value	\N
81	1	4	3	1	2023	7730188.00	t	A	Official value	\N
82	1	4	1	1	2024	2921518.00	ha	A	Official value	\N
83	1	4	2	1	2024	2612.70	kg/ha	A	Official value	\N
84	1	4	3	1	2024	7633178.00	t	A	Official value	\N
85	2	1	1	1	2018	42158995.00	ha	A	Official value	\N
86	2	1	2	1	2018	6104.20	kg/ha	A	Official value	\N
87	2	1	3	1	2018	257348659.00	t	A	Official value	\N
88	2	1	1	1	2019	41309740.00	ha	A	Official value	\N
89	2	1	2	1	2019	6317.10	kg/ha	A	Official value	\N
90	2	1	3	1	2019	260957662.00	t	A	Official value	\N
91	2	1	1	1	2020	41292000.00	ha	A	Official value	\N
92	2	1	2	1	2020	6317.80	kg/ha	A	Official value	\N
93	2	1	3	1	2020	260876476.33	t	A	Official value	\N
94	2	1	1	1	2021	43355859.00	ha	A	Official value	\N
95	2	1	2	1	2021	6291.20	kg/ha	A	Official value	\N
96	2	1	3	1	2021	272762124.00	t	A	Official value	\N
97	2	1	1	1	2022	43105153.00	ha	A	Official value	\N
98	2	1	2	1	2022	6436.10	kg/ha	A	Official value	\N
99	2	1	3	1	2022	277430136.00	t	A	Official value	\N
100	2	1	1	1	2023	44255930.00	ha	A	Official value	\N
101	2	1	2	1	2023	6531.70	kg/ha	A	Official value	\N
102	2	1	3	1	2023	289065681.00	t	A	Official value	\N
103	2	1	1	1	2024	44777349.00	ha	A	Official value	\N
104	2	1	2	1	2024	6591.30	kg/ha	A	Official value	\N
105	2	1	3	1	2024	295140069.93	t	A	Official value	\N
106	2	2	1	1	2018	30460956.00	ha	A	Official value	\N
107	2	2	2	1	2018	7028.00	kg/ha	A	Official value	\N
108	2	2	3	1	2018	214078796.00	t	A	Official value	\N
109	2	2	1	1	2019	29960066.00	ha	A	Official value	\N
110	2	2	2	1	2019	7056.20	kg/ha	A	Official value	\N
111	2	2	3	1	2019	211405211.00	t	A	Official value	\N
112	2	2	1	1	2020	30341784.00	ha	A	Official value	\N
113	2	2	2	1	2020	7040.20	kg/ha	A	Official value	\N
114	2	2	3	1	2020	213610729.00	t	A	Official value	\N
115	2	2	1	1	2021	30145222.00	ha	A	Official value	\N
116	2	2	2	1	2021	7112.40	kg/ha	A	Official value	\N
117	2	2	3	1	2021	214403870.00	t	A	Official value	\N
118	2	2	1	1	2022	29688701.00	ha	A	Official value	\N
119	2	2	2	1	2022	7075.80	kg/ha	A	Official value	\N
120	2	2	3	1	2022	210070577.00	t	A	Official value	\N
121	2	2	1	1	2023	29171513.00	ha	A	Official value	\N
122	2	2	2	1	2023	7132.40	kg/ha	A	Official value	\N
123	2	2	3	1	2023	208063574.00	t	A	Official value	\N
124	2	2	1	1	2024	29256900.00	ha	A	Official value	\N
125	2	2	2	1	2024	7149.50	kg/ha	A	Official value	\N
126	2	2	3	1	2024	209173000.00	t	A	Official value	\N
127	2	3	1	1	2018	8415791.00	ha	A	Official value	\N
128	2	3	2	1	2018	1897.80	kg/ha	A	Official value	\N
129	2	3	3	1	2018	15971504.00	t	A	Official value	\N
130	2	3	1	1	2019	9303405.00	ha	A	Official value	\N
131	2	3	2	1	2019	1946.00	kg/ha	A	Official value	\N
132	2	3	3	1	2019	18104776.00	t	A	Official value	\N
133	2	3	1	1	2020	9885928.00	ha	A	Official value	\N
134	2	3	2	1	2020	1983.10	kg/ha	A	Official value	\N
135	2	3	3	1	2020	19604447.42	t	A	Official value	\N
136	2	3	1	1	2021	8418786.00	ha	A	Official value	\N
137	2	3	2	1	2021	1948.00	kg/ha	A	Official value	\N
138	2	3	3	1	2021	16399594.00	t	A	Official value	\N
139	2	3	1	1	2022	10247695.00	ha	A	Official value	\N
140	2	3	2	1	2022	1979.90	kg/ha	A	Official value	\N
141	2	3	3	1	2022	20288930.00	t	A	Official value	\N
142	2	3	1	1	2023	10478282.00	ha	A	Official value	\N
143	2	3	2	1	2023	1989.60	kg/ha	A	Official value	\N
144	2	3	3	1	2023	20847655.00	t	A	Official value	\N
145	2	3	1	1	2024	10323000.00	ha	A	Official value	\N
146	2	3	2	1	2024	2000.90	kg/ha	A	Official value	\N
147	2	3	3	1	2024	20655000.00	t	A	Official value	\N
148	2	4	1	1	2018	24268721.00	ha	A	Official value	\N
149	2	4	2	1	2018	5416.30	kg/ha	A	Official value	\N
150	2	4	3	1	2018	131446596.00	t	A	Official value	\N
151	2	4	1	1	2019	23732560.00	ha	A	Official value	\N
152	2	4	2	1	2019	5629.40	kg/ha	A	Official value	\N
153	2	4	3	1	2019	133601131.00	t	A	Official value	\N
154	2	4	1	1	2020	23383000.00	ha	A	Official value	\N
155	2	4	2	1	2020	5741.60	kg/ha	A	Official value	\N
156	2	4	3	1	2020	134256000.00	t	A	Official value	\N
157	2	4	1	1	2021	23570400.00	ha	A	Official value	\N
158	2	4	2	1	2021	5810.20	kg/ha	A	Official value	\N
159	2	4	3	1	2021	136949000.00	t	A	Official value	\N
160	2	4	1	1	2022	23522000.00	ha	A	Official value	\N
161	2	4	2	1	2022	5855.20	kg/ha	A	Official value	\N
162	2	4	3	1	2022	137726000.00	t	A	Official value	\N
163	2	4	1	1	2023	23629200.00	ha	A	Official value	\N
164	2	4	2	1	2023	5780.70	kg/ha	A	Official value	\N
165	2	4	3	1	2023	136594100.00	t	A	Official value	\N
166	2	4	1	1	2024	23589400.00	ha	A	Official value	\N
167	2	4	2	1	2024	5939.30	kg/ha	A	Official value	\N
168	2	4	3	1	2024	140105000.00	t	A	Official value	\N
169	3	1	1	1	2018	9276951.00	ha	A	Official value	\N
170	3	1	2	1	2018	3023.40	kg/ha	A	Official value	\N
171	3	1	3	1	2018	28048097.70	t	A	Official value	\N
172	3	1	1	1	2019	9249478.00	ha	A	Official value	\N
173	3	1	2	1	2019	2998.10	kg/ha	A	Official value	\N
174	3	1	3	1	2019	27730830.78	t	A	Official value	\N
175	3	1	1	1	2020	9771598.00	ha	A	Official value	\N
176	3	1	2	1	2020	3161.40	kg/ha	A	Official value	\N
177	3	1	3	1	2020	30891725.28	t	A	Official value	\N
178	3	1	1	1	2021	9921097.00	ha	A	Official value	\N
179	3	1	2	1	2021	3303.30	kg/ha	A	Official value	\N
180	3	1	3	1	2021	32772407.24	t	A	Official value	\N
181	3	1	1	1	2022	10226318.00	ha	A	Official value	\N
182	3	1	2	1	2022	3395.40	kg/ha	A	Official value	\N
183	3	1	3	1	2022	34722657.26	t	A	Official value	\N
184	3	1	1	1	2023	11019656.00	ha	A	Official value	\N
185	3	1	2	1	2023	3326.50	kg/ha	A	Official value	\N
186	3	1	3	1	2023	36656692.78	t	A	Official value	\N
187	3	1	1	1	2024	11349065.00	ha	A	Official value	\N
188	3	1	2	1	2024	3544.80	kg/ha	A	Official value	\N
189	3	1	3	1	2024	40230572.74	t	A	Official value	\N
190	3	2	1	1	2018	44389153.00	ha	A	Official value	\N
191	3	2	2	1	2018	3976.10	kg/ha	A	Official value	\N
192	3	2	3	1	2018	176493653.91	t	A	Official value	\N
193	3	2	1	1	2019	43205052.00	ha	A	Official value	\N
194	3	2	2	1	2019	4052.10	kg/ha	A	Official value	\N
195	3	2	3	1	2019	175071504.27	t	A	Official value	\N
196	3	2	1	1	2020	45007310.00	ha	A	Official value	\N
197	3	2	2	1	2020	4059.40	kg/ha	A	Official value	\N
198	3	2	3	1	2020	182702924.12	t	A	Official value	\N
199	3	2	1	1	2021	46449121.00	ha	A	Official value	\N
200	3	2	2	1	2021	4203.30	kg/ha	A	Official value	\N
201	3	2	3	1	2021	195241449.38	t	A	Official value	\N
202	3	2	1	1	2022	45643151.00	ha	A	Official value	\N
203	3	2	2	1	2022	4238.80	kg/ha	A	Official value	\N
204	3	2	3	1	2022	193473289.35	t	A	Official value	\N
205	3	2	1	1	2023	48163285.00	ha	A	Official value	\N
206	3	2	2	1	2023	4313.50	kg/ha	A	Official value	\N
207	3	2	3	1	2023	207753551.26	t	A	Official value	\N
208	3	2	1	1	2024	50511930.00	ha	A	Official value	\N
209	3	2	2	1	2024	4313.20	kg/ha	A	Official value	\N
210	3	2	3	1	2024	217867864.16	t	A	Official value	\N
211	3	3	1	1	2018	11131257.00	ha	A	Official value	\N
212	3	3	2	1	2018	1191.90	kg/ha	A	Official value	\N
213	3	3	3	1	2018	13267518.80	t	A	Official value	\N
214	3	3	1	1	2019	12192707.00	ha	A	Official value	\N
215	3	3	2	1	2019	920.70	kg/ha	A	Official value	\N
216	3	3	3	1	2019	11225853.40	t	A	Official value	\N
217	3	3	1	1	2020	12918278.00	ha	A	Official value	\N
218	3	3	2	1	2020	976.20	kg/ha	A	Official value	\N
219	3	3	3	1	2020	12610296.12	t	A	Official value	\N
220	3	3	1	1	2021	12146576.00	ha	A	Official value	\N
221	3	3	2	1	2021	1069.20	kg/ha	A	Official value	\N
222	3	3	3	1	2021	12986722.00	t	A	Official value	\N
223	3	3	1	1	2022	13084089.00	ha	A	Official value	\N
224	3	3	2	1	2022	1145.30	kg/ha	A	Official value	\N
225	3	3	3	1	2022	14984927.37	t	A	Official value	\N
226	3	3	1	1	2023	13254897.00	ha	A	Official value	\N
227	3	3	2	1	2023	985.40	kg/ha	A	Official value	\N
228	3	3	3	1	2023	13061988.83	t	A	Official value	\N
229	3	3	1	1	2024	12939104.00	ha	A	Official value	\N
230	3	3	2	1	2024	1169.50	kg/ha	A	Official value	\N
231	3	3	3	1	2024	15132082.17	t	A	Official value	\N
232	3	4	1	1	2018	29650590.00	ha	A	Official value	\N
233	3	4	2	1	2018	3368.20	kg/ha	A	Official value	\N
234	3	4	3	1	2018	99869520.00	t	A	Official value	\N
235	3	4	1	1	2019	29318780.00	ha	A	Official value	\N
236	3	4	2	1	2019	3533.40	kg/ha	A	Official value	\N
237	3	4	3	1	2019	103596230.00	t	A	Official value	\N
238	3	4	1	1	2020	31357020.00	ha	A	Official value	\N
239	3	4	2	1	2020	3439.80	kg/ha	A	Official value	\N
240	3	4	3	1	2020	107860510.00	t	A	Official value	\N
241	3	4	1	1	2021	31125160.00	ha	A	Official value	\N
242	3	4	2	1	2021	3520.80	kg/ha	A	Official value	\N
243	3	4	3	1	2021	109586500.00	t	A	Official value	\N
244	3	4	1	1	2022	30458530.00	ha	A	Official value	\N
245	3	4	2	1	2022	3537.30	kg/ha	A	Official value	\N
246	3	4	3	1	2022	107742070.00	t	A	Official value	\N
247	3	4	1	1	2023	31400716.00	ha	A	Official value	\N
248	3	4	2	1	2023	3520.70	kg/ha	A	Official value	\N
249	3	4	3	1	2023	110553675.31	t	A	Official value	\N
250	3	4	1	1	2024	31832884.00	ha	A	Official value	\N
251	3	4	2	1	2024	3559.00	kg/ha	A	Official value	\N
252	3	4	3	1	2024	113292368.00	t	A	Official value	\N
253	4	1	1	1	2018	32891580.00	ha	A	Official value	\N
254	4	1	2	1	2018	11074.60	kg/ha	A	Official value	\N
255	4	1	3	1	2018	364262150.00	t	A	Official value	\N
256	4	1	1	1	2019	32916270.00	ha	A	Official value	\N
257	4	1	2	1	2019	10510.40	kg/ha	A	Official value	\N
258	4	1	3	1	2019	345962110.00	t	A	Official value	\N
259	4	1	1	1	2020	33311250.00	ha	A	Official value	\N
260	4	1	2	1	2020	10760.50	kg/ha	A	Official value	\N
261	4	1	3	1	2020	358447310.00	t	A	Official value	\N
262	4	1	1	1	2021	34393800.00	ha	A	Official value	\N
263	4	1	2	1	2021	11091.20	kg/ha	A	Official value	\N
264	4	1	3	1	2021	381469380.00	t	A	Official value	\N
265	4	1	1	1	2022	31851130.00	ha	A	Official value	\N
266	4	1	2	1	2022	10886.30	kg/ha	A	Official value	\N
267	4	1	3	1	2022	346739460.00	t	A	Official value	\N
268	4	1	1	1	2023	35010950.00	ha	A	Official value	\N
269	4	1	2	1	2023	11130.60	kg/ha	A	Official value	\N
270	4	1	3	1	2023	389694460.00	t	A	Official value	\N
271	4	1	1	1	2024	33547180.00	ha	A	Official value	\N
272	4	1	2	1	2024	11256.80	kg/ha	A	Official value	\N
273	4	1	3	1	2024	377632690.00	t	A	Official value	\N
274	4	2	1	1	2018	1177650.00	ha	A	Official value	\N
275	4	2	2	1	2018	8621.30	kg/ha	A	Official value	\N
276	4	2	3	1	2018	10152890.00	t	A	Official value	\N
277	4	2	1	1	2019	1002420.00	ha	A	Official value	\N
278	4	2	2	1	2019	8375.90	kg/ha	A	Official value	\N
279	4	2	3	1	2019	8396180.00	t	A	Official value	\N
280	4	2	1	1	2020	1208400.00	ha	A	Official value	\N
281	4	2	2	1	2020	8540.10	kg/ha	A	Official value	\N
282	4	2	3	1	2020	10319860.00	t	A	Official value	\N
283	4	2	1	1	2021	1002820.00	ha	A	Official value	\N
284	4	2	2	1	2021	8641.60	kg/ha	A	Official value	\N
285	4	2	3	1	2021	8665970.00	t	A	Official value	\N
286	4	2	1	1	2022	876960.00	ha	A	Official value	\N
287	4	2	2	1	2022	8277.80	kg/ha	A	Official value	\N
288	4	2	3	1	2022	7259340.00	t	A	Official value	\N
289	4	2	1	1	2023	1154990.00	ha	A	Official value	\N
290	4	2	2	1	2023	8572.80	kg/ha	A	Official value	\N
291	4	2	3	1	2023	9901510.00	t	A	Official value	\N
292	4	2	1	1	2024	1160250.00	ha	A	Official value	\N
293	4	2	2	1	2024	8684.10	kg/ha	A	Official value	\N
294	4	2	3	1	2024	10075780.00	t	A	Official value	\N
295	4	3	1	1	2018	35448420.00	ha	A	Official value	\N
296	4	3	2	1	2018	3399.70	kg/ha	A	Official value	\N
297	4	3	3	1	2018	120514490.00	t	A	Official value	\N
298	4	3	1	1	2019	30327060.00	ha	A	Official value	\N
299	4	3	2	1	2019	3187.50	kg/ha	A	Official value	\N
300	4	3	3	1	2019	96667090.00	t	A	Official value	\N
301	4	3	1	1	2020	33428610.00	ha	A	Official value	\N
302	4	3	2	1	2020	3432.70	kg/ha	A	Official value	\N
303	4	3	3	1	2020	114748940.00	t	A	Official value	\N
304	4	3	1	1	2021	34929220.00	ha	A	Official value	\N
305	4	3	2	1	2021	3478.60	kg/ha	A	Official value	\N
306	4	3	3	1	2021	121503600.00	t	A	Official value	\N
307	4	3	1	1	2022	34873760.00	ha	A	Official value	\N
308	4	3	2	1	2022	3332.60	kg/ha	A	Official value	\N
309	4	3	3	1	2022	116220720.00	t	A	Official value	\N
310	4	3	1	1	2023	33294250.00	ha	A	Official value	\N
311	4	3	2	1	2023	3402.20	kg/ha	A	Official value	\N
312	4	3	3	1	2023	113272630.00	t	A	Official value	\N
313	4	3	1	1	2024	34823570.00	ha	A	Official value	\N
314	4	3	2	1	2024	3412.50	kg/ha	A	Official value	\N
315	4	3	3	1	2024	118836440.00	t	A	Official value	\N
316	4	4	1	1	2018	16030580.00	ha	A	Official value	\N
317	4	4	2	1	2018	3200.50	kg/ha	A	Official value	\N
318	4	4	3	1	2018	51305540.00	t	A	Official value	\N
319	4	4	1	1	2019	15132980.00	ha	A	Official value	\N
320	4	4	2	1	2019	3474.60	kg/ha	A	Official value	\N
321	4	4	3	1	2019	52580890.00	t	A	Official value	\N
322	4	4	1	1	2020	14888140.00	ha	A	Official value	\N
323	4	4	2	1	2020	3341.70	kg/ha	A	Official value	\N
324	4	4	3	1	2020	49751180.00	t	A	Official value	\N
325	4	4	1	1	2021	15032210.00	ha	A	Official value	\N
326	4	4	2	1	2021	2980.50	kg/ha	A	Official value	\N
327	4	4	3	1	2021	44803690.00	t	A	Official value	\N
328	4	4	1	1	2022	14360420.00	ha	A	Official value	\N
329	4	4	2	1	2022	3126.50	kg/ha	A	Official value	\N
330	4	4	3	1	2022	44897830.00	t	A	Official value	\N
331	4	4	1	1	2023	15083610.00	ha	A	Official value	\N
332	4	4	2	1	2023	3269.40	kg/ha	A	Official value	\N
333	4	4	3	1	2023	49313930.00	t	A	Official value	\N
334	4	4	1	1	2024	15568020.00	ha	A	Official value	\N
335	4	4	2	1	2024	3446.20	kg/ha	A	Official value	\N
336	4	4	3	1	2024	53650020.00	t	A	Official value	\N
\.


--
-- Name: country country_area_code_m49_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.country
    ADD CONSTRAINT country_area_code_m49_key UNIQUE (area_code_m49);


--
-- Name: country country_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.country
    ADD CONSTRAINT country_pkey PRIMARY KEY (country_id);


--
-- Name: crop crop_item_code_cpc_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.crop
    ADD CONSTRAINT crop_item_code_cpc_key UNIQUE (item_code_cpc);


--
-- Name: crop crop_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.crop
    ADD CONSTRAINT crop_pkey PRIMARY KEY (crop_id);


--
-- Name: data_source data_source_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.data_source
    ADD CONSTRAINT data_source_pkey PRIMARY KEY (source_id);


--
-- Name: element element_element_code_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.element
    ADD CONSTRAINT element_element_code_key UNIQUE (element_code);


--
-- Name: element element_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.element
    ADD CONSTRAINT element_pkey PRIMARY KEY (element_id);


--
-- Name: observation observation_country_id_crop_id_element_id_year_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.observation
    ADD CONSTRAINT observation_country_id_crop_id_element_id_year_key UNIQUE (country_id, crop_id, element_id, year);


--
-- Name: observation observation_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.observation
    ADD CONSTRAINT observation_pkey PRIMARY KEY (observation_id);


--
-- Name: observation observation_country_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.observation
    ADD CONSTRAINT observation_country_id_fkey FOREIGN KEY (country_id) REFERENCES public.country(country_id);


--
-- Name: observation observation_crop_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.observation
    ADD CONSTRAINT observation_crop_id_fkey FOREIGN KEY (crop_id) REFERENCES public.crop(crop_id);


--
-- Name: observation observation_element_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.observation
    ADD CONSTRAINT observation_element_id_fkey FOREIGN KEY (element_id) REFERENCES public.element(element_id);


--
-- Name: observation observation_source_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.observation
    ADD CONSTRAINT observation_source_id_fkey FOREIGN KEY (source_id) REFERENCES public.data_source(source_id);


--
-- PostgreSQL database dump complete
--

\unrestrict lsEzSXXOB2dPlGGt4338TrPqDM62IUk9UNX32fk8RIeuZ81jdE8wRFZEGi3dbj4

