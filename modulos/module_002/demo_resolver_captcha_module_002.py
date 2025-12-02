#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Demo del módulo 'module_002' - ImageToTextTask de CapSolver
============================================================

Módulo: module_002
Precisión: 95%
Última actualización: 2025-12-02

"""
import base64
import os
import json
import sys
from typing import Optional
from pathlib import Path

# Cargar variables de entorno desde .env
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent.parent / '.env'
    load_dotenv(env_path)
except ImportError:
    print("⚠️ python-dotenv no instalado. Usando variables de entorno del sistema.")

try:
    import requests
except Exception:
    print("❌ Instala dependencias: pip install -r requirements.txt")
    sys.exit(1)

API_URL = "https://api.capsolver.com/createTask"

# Imagen de ejemplo embebida (del módulo module_002 de CapSolver)
# Placeholder - reemplazar con imagen real del módulo
EXAMPLE_IMAGE_BASE64 = "R0lGODlhoAA8AAAAACH/C05FVFNDQVBFMi4wAwEAAAAsAAAAAKAAPACA////AAAAAv+Ej6nL7Q+jnLTai7PevPsPhuJIluaJpurKtu4Lx/JM1/YY3HKu9z7vC+qABqLwiBQZFcvkp2kzQgFTZwZYXeWyVpC0WwqIYdLvgcg9jdcmsdt9+47JVPQG7njr34y5x0+1kKZ1VhRYJ4HXsMfY5zdoYWdIiIAFWJmoyKRZx3m21lixhTbHptK0NQl1Kej5CfnKyMexNBpjatbJ5VrECrFXqcmbkCr4MpVaHPvrqxvpKqsXaYzCsxqI2hzsO0vBGy2dV3jIgvppqNy7C629+N2tfq06OWPb6z782tq+v8qujacYrDaIxmFz9sBTqAjD4C1b5OgYOYHEiPELF2uhI3//zRz2IXfQhSVdAbexkmURHMeVG3OdrIEFHRtrJOOh3GayI8CdWWiOG/gnWUxMqlQCe2gRn9KN04CGwDXUIEmPwvj1a4mVCT2QdEJu1To1T8B8TMvu+4qIVEVCtuTF9LjJGtmzZn+aomd1h9yDoEwyk+v0nc5SXNPlElnI3qgy60AFRiZ4JOC85domptbpL8YnPMECRpJuYtyLR710TnkvGNpbb9GlbHyTFmSdfAvCvEw09FyjlDFsTov5B1Gu+hI+ikaiZDJ1qUFPgJsJeodsoYVL/eiXVotHop0qEd2cOE4wED3XGw4+Ivny3ruuXe8b/nX58Z20p48/f/ngYPX7Hf8PYH3YBUhggQYeiGCCCi7IYIMOPghhhBJOeEMBACwAAAAAoAA8AID///8AAAAC/4SPqcvtD6OctNqLs968+w+G4kiW5olmQcq27gvH8kzX9o3n+s73vrP6tYJCBLGI/BCPB2ZS5PxFnxfmtHalglZLX1arCX5lXatujOECAmyFmrZsG+RQeoSNrq4X+e3cDVhlx4dXCIE3V9jHwNX49gYX90iBCKR4GYWpqGe0t6Y2yAIJVFHZoLmZgJlo+rdhiOXZyHjXqmqbagTbVLnKGZeSJSamO7brFvpwzIuaXAvXCUrMbOz8uXjNmJt72n0yNdqFbM2sTT4Ovpw9MQztmtg03olOeH7rrH59lWkbgwjZjtWhfuvYWcuXj08gF0ccFfPEqho/ew/rpSPXZhe2Lf/i1lmBddGJL2UE9ZnrU1LUHznh4jmayE3fSHnmTp1rGA8GnVQti0lCda9ZTYsnu017NwPUwobNNN3zmSyh1FYfiW0kYcZjGaAVyyEbWs9mJl2ycChdSi3lsZRgac7rFW2WFGp7xCXseretz6KEPO4IZXcvyZ8c8RG0Q9HfpLNPBw+7amnfzncAkTAdVVDs4xBqJ7NkudJsWqb0Bpsc0s8h4huQH0s8LerfJ7K0bRwNndVrZK4mUoOEOC/H5MgDM/LWORwylODAl7JFKjOm4oWsvZVOI33EF6vCXSK96EH5q+3uaNUSf6Z5XSHowajS0t69/Pn0O8Svf7++/v38+/sV/w9ggAIOSGCBBh6IYIIKLsjgBAUAACwAAAAAoAA8AID///8AAAAC/4SPqcvtD6OctNqLs968+w+G4kiW5omm6sq27gsHlAzX9o3n+s73/g8MCh+0Q3GITCqXDVoxcGRKMdGp9VK9ahlHZ7YE1YWBY8D3SyxzoWw0qs3+ycrzecJtVC/gcIfew9dm4xb2NyHYFNinEGeAZ6FouPLkaFbJ+Ii41+i4eFcY+BHJUmVnmSiJwImJ9hfpKar5dte0mZrXemu7KruK5avSZWR5pmsGfGz8afiKDCErEtVFWSnprIoM/WzdrIzt3VE6LJ2FmFsO3sntq+13TWoXpzbWvmxbUd9ez/oYcnZ6yZS9Yctc7WOFCp2ygyYEEgPIqOAuaK/SFFuX6d0LgeyFLp1a1K3gKH5rMFrsd0JeJ2wEv3Wj2CgUwpKoTgYhJ04dn5k6Jd7bVfJiulmcqAWsdlCTRpJAm4q0QsenuydDr1llxjCYqpbHVibc5qVqqqulsrYo9zDZVLB1xAoNKnUIJScr5xkTtJRnXJd85W7tKo3p2rwzxtod6uIfXYe4MsIKZ5gq4Rhpj3LFyVbmhsiSH+/oCLHr34GDR47oVfGm6EOTde6MhlGzEJRmgyKW4Pg15cARQ5PWcBt2azB7fLvbogUt8uUe/TB/Dj16BJTSq1tnTv26kuzau3v/Dj68+PHky5s/jz69euYFAAAsAAAAAKAAPACA////AAAAAv+Ej6nL7Q+jnLTai7PevPsPhuJIluaJpurKtu4Lx/LMBvT92nay4z7c+wmHiyDxiEwqQcalk/mMlgLBXVOKLSKuKWrW5TVyR9Sy91vbGsKYssMMHwPOIjpRNy/KG25+PK7XszfxhyQ4CNEXWAUXOFeY8Wd2w4UnFjHpyGC3Jtm44cmZZqWm+abII/oAeJDZibgJ2bW1J4Z6hdqam7j7GAq7CLxS2ZuKW+xH/CtMq0pySGp1qTvoSl1h3cyZLcF9Ui3Y6gsuihzr7O196uzR5H5GpxOu3qzwicmebm6/r2Jnq60Kv22eVqErRm8gsw54xIV7BHHguXvjCiqciBEfOxTo7tZs8vgKmsWQIXshO7lRG5iOl0gFW/avnMl8NBEl5Agyjy9dIBlJMlaPgrqh+26m0dkyJzWU8VJKPJdsndMa4DKuIym0ZtSJC/1BdCOtlNE+RoEusmps6jClOtmaSiZvIcK5B9X6sJQTWtuz/bBpfXvHHg+4vCgy/Jv27jWXeQGOK/yTQ813dlsQazvtmsFlU3IZVtJQkTLIJT8fpmz6x8O9hFdx7YrpdWohAluDgi05lBOblZOMpMEbMJrEqmsPP+6aJ/LlsZk7j/U8+hvp1Ktbv449e/WO2rt7/w4+vPjx5MubP9+gAAAsAAAAAKAAPACA////AAAAAv+Ej6nL7Q+jnLTai7PevPsPhuJIluZZBujKtu4Lx/JMi2qN58y98ImvC56AwEdRiEwqlynFkQkFPaPU0LSKbTaK16z3wJUcu99cOKOaBtZBss7nNt7G6zobErfY72bx5a62J0iXRzFYh8M295HmBHho1/MY2QFZyAiwCJcJxumW1ujIZ7AnaSl1mPjjRNrK2eP6MxoxSEppW3kbU9oF2Gk4i6ebiZiKNmzytKmJG7qKK3qJTGx5iTCN8ngdS03sALppGyynXCo+Loy++7t93cgFLiuNaBpMD6xu8wuv6MkK7eqeu3zRdggEc5CcNQ9ENOnikbCft061aKmbhq3eumf/nuZA3NcKosdX5yoaLIcuo7yFyUiGo5dK0bBq47DZJIgQJwl7HNk57OYRXFA45uRtuahT5RA9/l4t2jHxnKSjKKt+UwrjKUl2FP19DOlU50CrGk+KzSoyFNGOT0c6PCuOqlyzLLVo3coNrJyc8wL5pZvk67tnb9VyFYSXnNnFBZUwc2eQWj8iHbuhShkxYY0woKKGdJa4J9YKmuOuxFLop5jR+ObyrTtjGcjPPT8jHnLQpJDOHDmvCiTZ2IiZp5B89dluIuh/JYta8Ss8NlQ9n/DelgFpN7cx0JZjgP2ctRZvlL/lLYN+Ohm46R23f6+hOnz3TOfbr3Qf/t38/GH1GP8PYICQCUhggQYeiGCCCi7IYINcOThCAQAsAAAAAKAAPACA////AAAAAv+Ej6nL7Q+jnLTai7PevPsPhuJIluaJpurKIkELx/JM1/aNZ+/r5v4v4QGHxKKRIwQkPcujM9J8Si+7RdRQnWp72OD2+7gyGQExeNU0H5JZZaMML8/kZy6VrIzr32qqvn9DZ5Xn9lbI97eXALfGlCgYeLUECdW1yLim6CL3iPRIeSLElkWKwdPmhmk1+RnnmNgymjp4OGm32KgKpZkHqev3G1vYZrupwHaYCergety6vAuNRtiFedo4nCa6Kb0q+dxNFqzSx1mNJWvZizqO+P3bPBFPc1q1bU/NZcsKqPweNS9MOxbX0OEqCNBSO17MpAVEF85fDGSSmJ1TBjHZuj//Df+Ji7jOBkCO5rIRqwUKnDZoDyGWGyiypMJL4xj5ssaRJqKdAkGGuqUuKLZ62DLpPIrUmRiYIXEsxTWLVD2i85jS9OjtXz8UCQ1RQmVwKEZ5DstqzZFmWLKCQPGY3NqLp7ePcNGQDHuRjkxBI31mzEoX8JBtuQ7yS4XMn9+/SrFyq0uO4lhxUYPia/pKrsQpxXTypWWwpQ6zV4uwKnoYMuKcGsyOsvojXjpXhNXmakWiKqzBnzUePNY2K+sPwZ4BUWNGpiF3i+V17OQUQuLlo+dAl5EWtOXCqo+Lxr6BbfA6kaCyBE6dfKDx6sH0g4y8/WCL8uuD7m4fbf79/Pv7Ff8PYIBeCEhggQYeiGCCCi7IIAkFAAAsAAAAAKAAPACA////AAAAAv+Ej6nL7Q+jnLTai7PevPsPhuJIluaJpurKtu4Lx/LMBfSN5/oO2fwvC/gcw0SRcQQql8yb0JBMAqTNqmX4tGprUEWROt2KRVnjeAt+HH3RdMt9RsBtUqG9TIRf7vgcG2km5xXW1cZnl4flcXiHQ9cXphfVw8i3gFhZU6lX8ien2KfY9UlIN4V4cOi12dix+XaZiik4WYF6aXh7iqe71/ry5JnGZrj6ySkLucuKYanSFimKpEybmmxLzfpLsQ17SvtoXVoceUw9nd3dHbHuDW7tJg2fjLyMXterlu8evRsLSOXPvkQN2rW7NyPcIChZTBF6+FAhPWQDDx5cdY6FJ0H/C6Oh2vhlmaqCFUtmpEeDnDiIKCfd0qZsoD907GSu4BUMU0NQj+R9Qyky5jmZNhmehOGQJTGeEneOC7XPokkwzhyVE2fKoc9wW48aGQqW6sUgza6S9FcUI0mxAcfGCCbLqNFhCnNha5tOaNqEoGJlhTvq69y7CHFBcosUYsiCgbMVmvmB6OG9fAOfldtxJeUJktdsTsxRM8NRG/V55cb2C2Ids7C4XqnUcNVOuhgpSRrXDO7RlJiR6KXtR2kJu+HJ801mbaYqOSMq5mbu9IhXTmBbbiw4MyUns1Ny5ESMeBw/pX4CKj+eyeJakdOfmeM+fln59OvbD30fTf79/Pv7Ef8PYIACDkhggQbyc2CCBBYAACwAAAAAoAA8AID///8AAAAC/4SPqcvtD6OctNqLs968+w+G4kiW5omm6sq27gsjQUzX9o3n+s4vcw/0/CTDoBFUbCSPzMTy8mxKFdFJdTodXn2MLZb38x68szBA/GWFA2irkm2DS7Xd8nmMYev1rz1fR3dnBle09CTn46eIKNNmtcjYZ2CHN+l4ZpfpZAn554R4+dAZOsIYaSjTVdl4WnZIuCgEKTl5x7WJaUtVm4p5OboX4kejtZYaiMurzFqhyFoY2ewZwwe7apuEiuz7Oz0GHBpMbZkbvWyWTJnpDcHOCUwhjoO++Xrdyxzvzp29n2jeQs46Xe0IRikGsA5Aec8iMIRhyhVBPIQoUvr2aZjDhP8P37Xz58JYLU8IQRXiBa2Tg30dPa4EqeLixWO+dGXLNwjcv4MsQbYMiS9nok/YBIHi9Mycv6UJuQWptkvQyEb1bLrjuLCn0p/E3qHztu1KSmlZyxriClGZyJlS1UWlg/bfmyrsNPbgOYiLJnIT41LBSrcVzK5Erx2qVOxvU7k7FaYkFVDmQbUz8Q5W7DizSyN56zDbQs8v2bnfFs+jGNRgLtX3ROsLvObyjoraJqqS6MoZB8Cx7YJBeW6v25WKY5GQBw8M6HtSiRfXLWyryibW1H6ALkzULCCmUuNr7fCGb8LLih6mlyZ9v5d806eBDMW9fFVu5teAL8o+Z/r6+/sb/w9ggAIOSGCBBh54H4JH4Kdggw4+CGGENhQAACwAAAAAoAA8AID///8AAAAC/4SPqcvtD6OctNqLs968+w+G4kiW5omm6sq27gtrATDH9o3nuljv/r/oAYcbYcJITJaQyqaKOYE6p9QqSRpsYLFWXOBb40qk4O5OzCBDwWzbV9mbCd8G9PzBzqND+v1L/lYGYXcQ15enQMdz6LdUGOYgh2AEOElzJFiHiBm3eJij2FlXSKoliZSZiBrYB8L4N0pzh2d5aXtr2Mi4ydcGE8ZKGyQ5uqoYoTeZmorh6zYXWKyMKl0qezzIrLnbON3tCl0de6v5qBqrjYf9yP3t/Ft5KWqNTH9N8e5NmR7J/yRKjJisNGvIXfPHaU26fP3WublXzlKocKT2fTKlxiFDgv8OYSWLZxCXQEq22jHht/EgMoQtAOUaCCwkmYiZWiXkqLCjN1DAgo0TOa/WT4YLdfpjqfIMO2PithXcia9jypQHv8UIBzBRNp3DpKL8ihRewG3K7P2s1cbPUaNew7bUak5oJ0jyDKaNwjZjV64PmT0NNfDstJANcRq+aeXkPIGBsfHCmzMy4h/Uoh3BpLUnpMcd1lq0+rZkrp6E1VV1q07vUtAsoI0FDJcaUJvNMrrmnITO4llmL6/G3dnvLiBZR1pjrQ85RowXKbMrxnoP3wx2mueOi8u3mb3KH37ovt0FyUjhfai9vAV9+SHg11eZ6T6+K/n069sfdD+//v38+/sR/w/gela1F2CBBh6IYIIWFAAALAAAAACgADwAgP///wAAAAL/hI+py+0Po5y02ouz3rz7D4biSJbmiabqyrbuCztBTNf2jef6vs/y4eMJh8TiKGhMVpALZsKpjDagFx9VirsCGVqsd4roAq7iLymATpcNs/YkPaahpeo6mR2hztnwOMq+BgPYZ+HGNWZl5/cU+DbYmFL3YKiwhzg1F2SJqQnyCFlCyEHJuHkJBAU36PFYo/aDB1tZSRpnFfYp2iEpZyoba3tJmmmrScbLt6m7tNzyKtNW27mFpAr5XPpZ2Ozs24T7hDpdmgzBncvNlc6yXkibjc2pF4/orW7vQqiYGpaXGF2ryblm9O6BCpWplTFx1cxZo9avnjyB+BjqQCeKmLhF//MSneJkMCS0ii+QWVQXEVgyYp06uhQJM0fBlbNQbQkGbk+0kSDvjTz4J52qd32cVCsajmJMXN5MXqyYMSUYUySZvqRodGYWqkzBnErlBpRQfMuc9oD6atpOPvXC2lzUU6lPq0BXaJX4rSXHYJY0xs0W8+7Zq/0CuVU5yZ5WbIIHg236EW7OvYgpjDVW1TFgtl7xcvYo1dGxf5mf5kIZ+tDQW9smtm1selVllXrKua2buK+2JIAkVPXbVvIHgrvNVGZyLVJuRcZFBHQFu0hfc5OaG7n1PPVN69K/YcDNXYUY8OHLm+9+5jwP8sLVq2fvPr78+fSPhIBfP7/+/fz7+wf/D2CAABQAACwAAAAAoAA8AID///8AAAAC/4SPqcvtD6OctNqLs968+w+G4kiW5omm6sq27guHQUzX9o1nc8732+4LCofEE/BwLCpJAWBySXx+pNBqpHlFUK2+LUDqNYSNXAY4gVU8t7OxqAl31+LxhxOtRbeP6Rad3vUHZ6emtvZllmgiOHjD2Je30IakWIf4tTMpBlnyOGdZcXc5Gnm3B5b21wkK09gQJocpRilLu/kYG8rqsosncZaJmcpnCCgMyYnR68d5dms7eCg8TVrc3Cio49rqShVcTYykmUk+bi2Jm3y1zR3rrDdbWAvBLg5qPLHMq14oWj3LppydereSEXx1cJ8TVZeQaUIUzRvESHr4LdN3Dkc6fP+jTDWMt2liSG/8jqErqSXhi40H2X3Dg0Wgg5Y0URbswdFeuJR7QE6MqfLmSZIoc2okyPBknmCM5v2jptRMSaNHvWwzJy1VSJ9coVYkCjYXM6s2YS6lRG5mTbBDxY5Vu/Csr5iykpANiHeoEpXYUnYVV7csT4R5vy7BCGgS01K0zPkarDeyziprP0qCV8zyBX2sqArpda+fBcebp17zHMhhNHkin241NNq0XVxR0r1S1HhcH7f06p1qGoQ2a82//MkI6umzUWm24JnqOUKwTuldWjcvg53e49uiKWavfv27+Jnex4/nbT499x/qebh597d9Kw7o5du/n/0l/v38+/sO/w9ggAIOSGCBBh4oQQEALAAAAACgADwAgP///wAAAAL/hI+py+0Po5y02ouz3rz7D4biSJbmiabqyrbuC8fyzAb0jV/2tOe+3EMEf8Si8fgZMnpKpJPUfEqjlihV+rs2AsNrUIsFCktgT9nHTacBZwnX8P62zer5q16HQ3Y2sF0vgqdGJLj2oMQHl5jQtyX0BphU+Ac1qMNmtYfICIkHMkljOAK5EMcWedA3SfppGeO6sQiomopp28jkiSlqGwt7x3pYmrrWqHi6W2v1O1iY8esCjWzalIg7FkntIL3Ky+MN7LfYpRdcjl27ZK7Im0chHb2+p2BMnH5rXE8szy2v7t9ClKB0pMjNwncNILtl6+DRA/eqm0BEuBJy2jetlL9+/woXopFoapvBetd6DYO4i6G4jgE5kuuESo4cVBr5oUT5iGXLjcXOsTuZ7xa6nFt4enE4A2cymsiGMumFdOlDm1R1hhNJBdqXY8NqqvxXLWpSgALL5eEjkyujmEaLhlV6Q2nZkgTNjiuDM685sXH1ynKEFt+2mmAL56QE42Y7Q/r2PeWKOKVhj2G0MubRNOapTW7aOo6cePFls5xyLXFE75/bw3A/rkJ97+Q9qxVgdXvyemhszRQDh3A5EImuqa0z29st6ZCzMGuxnTF4ELQvvridnj7IPHvRZ9qrm3zXPbxxYW7Emz+Pnmn69R0ysX8PP/51+Vk40KaPP7/+/fz7+wn/D2CAAg5IXwEALAAAAACgADwAgP///wAAAAL/hI+py+0Po5y02ouz3rz7D4biSJbmiabqyrbuC8fyTNf2DQWRjvf+D5zpeMFiTkJEJBVLo3PUfEoxyyjAOs3urkftD3sAJ5JEsffcGHLRtaF5HMby5ovA22K/3/L5i91AtwbI1cek9DfYwVcYtMg3UTYW+Ucn1ueISIWZubfpl8kZliioFrf5uHGqd7KohCcpSgYYKXrVakoWColJg2pICAcX1aQriFunWrzjG8PIQJl2OVu3BjqsnOy8q8zC/EAcOGpsiwjmjVulvczdze46fTynHow9T37tLpmfch4NOj0MnrxB2uzdQ7ZvVkIUBhXGqZbrHyFa7/Q9s9cP4SpW/5xuVSzngJIbiiExmtyXEUahU7FGgSw1cqStauLI+buZo+GLbOrUXHIWrlYVJtwM6jzYw5E+XUPBHSoDUuPFeuxSCpnncSYsqKW0jpuKE6G/hS4y9vNJTShaYLVsgn1L9KiMhtIIekU1CVZbglhP4iO7sypTpkTthrQoNfFTwIHNQXOFDem7jYjFLpVClzBWtY+/6jEaympS0LncUuv6FdiqokBFj7biDeq4vMhKMMvq5JwvYp4rHvLtoSCvJzwLB3uGhPLhuJ4aJbvo1c+v1CCeA2kuZ7mxgNQ5DmdDs2Za7XPlJv0mHbwX2GrJq3+PHr78+fTrgx+aXrn9Ivr3+xP/D2CAAg5IYIEGHohgggouKEUBACwAAAAAoAA8AID///8AAAAC/4SPqcvtD6OctNqLs968+w+G4kiW5omm6sq27gvH8kzX9o3n+s73UhDwCTHBRVFxdACHTEuyUVw2p6In9aqEGrHchNXwBB7DYNTXJ04HrefwmRF9V9VCNZ3oLYPfXynInqYDKFYRBTCmh7Amp+jHWDj4qHKnldG2RAiFafcRSZO5dbCWdXiIqagJFwnaGSjj2onkdZloCktpuoH7wgpxilpK6Bjn59tru8h5AQvDrFRcKprX2OgYPXu5Kom9bXL8nOQWirqo5wYtyrz74NyMzj4al5sbPm38jWz0rrrvAgqI5J08dbKABeTzrZ2+fv60sWKjKtoxhpuyWbzXLYXDf//0pHkMRMbjnoMXFzJS+ErhunJ7XCGCaJCYJoQn8aXsBzKYsGAtr00z5DMdzZkzGd4EN/BUOJfF5PHExq8kyYwtbNqq1oaeNXFRu5o0SbUqxV8V4TkddY8oP7B1xo6RInDeVavSbNpFhzJH3odB1ybjkwgfSmd5Be27NZKdXHuIJgx+SFfvxF5ws8YzWAvSUKFGDTdtx1Jf5rowI9xduq6Hw1ChF9rzBtlT20FaGisW+VoX5dVoUmP9YXqx7tq0uTSOjFtiQHeFh9imgPZjF+c4JYWd/gm79g5Um26nEvb6d0HAx5s/jz69+vXsobfvIv69/Pn069u/jz+//v1UCgAALAAAAACgADwAgP///wAAAAL/hI+py+0Po5y02otxyLz7Dz6bNIbmiabqyrbuC8fyTNf2jef6zvf+DwwKVaWh8YhEjoqKZTMJRW0CVGb0OrEytwsr1khFeL+1qpkY0ZKl5rYmfJg64Ak6oDiuVJXt89u7VGJXx/XEMEjoduej+LGXFxeW5zflt2gAB3nX14izR5L2eRk3Wvd0JnopqMeZSmMpgtj0iLkoJ1e7aUiKicurS1LpOjPcAHtoFyi2/LspeUtXyAzRSVyMLJuYO6YJrCoM/OlEcWzdrR2bPV1ZS2t8K3Y+qw5z/d59jOh7uBy4/20vkTwWovpgEwRIkq0001Rta4en3MEdj1ppCehslcKH/w17lfKIp9e/iRQtVnN2kFIuj99WevMFjhfCORhlnCxnyWSyjU5CChuXbBtMmvReXcunk1OXSB2ZYjNFrqa5Sfosouu3tJ3IjygTco1XtAy9YQZJrjLWjGumcAtxIZRqFBLZo5HO1v0aCm3TkzwCzg3LVyYyh7o02c04MC7VhPjE8V3Ldp1DwxIZqStG96dPR3MaVv4hMXRNup0Nu4QoNGwPpNk+1+XGYZzW04GDJF1MLR/UC7AFql5tkmjuoGp57/7VKorSdPg6gxh50eqae4kZepCnc3oXyCIEp40dknrtL3APe+swKdhv7TTrsVfynnzW+PTr29djofp90E33+xj/D2CA8BknYIEGHohgggrit2CDDj64QwEALAAAAACgADwAgP///wAAAAL/hI+py+0Po5y02ouz3rz7vwTgSJbmiabqqojsC8fyTHdujef6zs93Dyz9gsSi8RgbHpQJJvKJcragVMpQWs1aAthMV7tzfa2I2xh8+qkBom9bMuaew/K6sPyWt67T/qOuZwQIeBFY1mTABZfIVoE1aNcDaeioeMhgqWjGyKbZuHQZ2jBpiUNoU9rklAe6lNm46XA2mUMpGxF5KCbWqtSmF4vIuZXrY4uZipyaKcUbsrv51hk8UWw8e7znC7r7qc396+2ZuDqaDWNtnvzc/EkN6z6syx0Pd46+LpuvZujM9Hgp2bIpj+7hmzMNQiRn8Fq5M7ONH6VwfwwedDVI1T48/2vc4CFHTlqxbvby0SCVEWOXU/Q6uVLHKdovVqI0IlSBkmVIZToTyqtI8580RL4syugZUiJElPOmFY3F0KHUV+xuskiXVGXOkYzieBOG1aU6kzoMTiSlbaifry+HeqKKSavVF2YFIlXZpx9AsBrjOp1Ll6xPvKMS8gH3Z+25K2ElCbbVGFoIv2xD8eInqjGQyOuMjlS7Vqpit4SpLD7meWHNLZXFxdQcJB1W2IYxim4Nr1zTv1o+Z4OtWrTXW5Wh3SWyFSZQ0O88QJR7nAdafW5KCcZNXF9aSEdSUl8TetjlQom/RwcTvPxq5xho975+mDKaJ0bXgwA8P7/+3uj21ym6/QF+/vVnw4D/2beIgQouyB+DDgqT4IMSTkhhhRZeiGGGGm7I4QkFAAAsAAAAAKAAPACA////AAAAAv+Ej6nL7Q+jnLTai7PevPsPhuJIZkGJpurKtu4Lx/J1HvWM59+t9/4PDAqHL17ESEzKkMomzQmdMZkcalQKsE602iswALYpTrUypetFgNdok7qN7LbTWTZ7VDbXeXpx1mA21RAGZWdHwzf25icxx/hmSHS4sXb0RwZRWcl4Q8ZleOcTWkU4iHlpGtb5gHnqALqJE0ta+qcGeIurK7ZZ22oCKjtrmjmcZ6SHjEuYZwsyuVSbija7+pg8purM4LrrnS1dNMw9Dr7A7LkdZ5t4GajYWO4ifx4OvvqLam1zHKeNym/OKCm+BgKylwCaN1frFJ0q1a5Owmk9esGCRC1cqIb/5s4t61PBIEFY0ETeoveI1yJmJ5fp4pgQpTiDA+kFg5SSyj9O7LYtIocwWrlRNUnuc6kT3rc9+rbIjGFyTyejFxe+dJYuV0Bf/LrWCyrs01SSGFn6PMiN3Nmja6PqQFlNYUxlErv5nIoT5KCtjmDALQhWoSe2OfkU9KpXbpC/hoMeQ7t0l5VmbV3ycivKJuCM1uhm2nsXbeMo8miCPahqZ+TPZ0aTHifyqUku9VhLxuiFqkabUldrjedxWt+3VL8K2vrR95alEasWugm02G7UbmxLhU4nunWlKXQazW58ucTFzsGjHs6q+5GnV9hbMg9fVvwhGjugn1/CM/79ePi3IPcPYEoh3BdggQayQGBwBy7IYIMOPghhDglGSGGFDBYAACwAAAAAoAA8AID///8AAAAC/4SPqcvtD6OctNqLs968+48F4EiW5omm6sq27gvH8kzXr2jn+s73D+4L9oAwovCITJ6MOOMC6ExElVTFNHOt7ohZB7ch6mpZzEgZJB6jp2lD01oJyOfUub0UdgPu+74f8fV30GZX2HZjSGehyMAFBQgJdfYEkchoYykXokmp1/Qm+Kkn5dnHaWaZw8exOrrH+Oia9/oWFRvXKnPpJZY7CAo7KHvKC3hIS6yb3Lj7tAz6Kjzs6gZNvYyKjagt1Wx1Cs4N5ucEnXf7410k3t1LF1hd6ikeHm2Py06m7uy++3Xe6JcggdIW7dtGwdc3NtU0SSpo6pw1eQXLHUT4y5vCdv/GSHmc1s0eOkIXMWZamK4kE0kS/5GT5aXhsRWZDLWzlYiUQ2qhhF2ZFQ0oznzrchnlU3NnLYpmesIrd3OmPo3+kuY0dS/MxIFLYWlFJ1Nqi41Hrxp71vGHx0kQHW1URS9ZIV7YgKoN2BZS1CQHq9bNSMzhO71w4HWK9ZZHX7kqdwYlzJPw4HmR59aJa/EnssRs02L9+DLxkH3NGqO9xtQn10qiR7Mpre4T0UprUW2ejQl2XdPjFhEc+PK25SNWX/f7Khb0haRCrILJN9gucNp44UQdHsQsM9yekz+HTLekltbjvKupIb739PPEZ5pnD7/6hvfx63ehX9+35Pz8Z+Ag749CGv8BCOCABB6IYIIKLshggw6O92CEEk5IYYUNFAAALAAAAACgADwAgP///wAAAAL/hI+py+0Po5y02ouz3rz7D4biSIJBiabqyrbuC8dyes72jef6zvf+UfsJFcGh8XgpIpcAJaLmNESZTOeUiKVqpcGraauDUoqnbsIMbgTW7NK6iZ6UvXL6jo1/W9oMcR7Kd9Y3+PBnN2MYOKYHtCD21GcWdXiWSMmS14EHMUcWB9n4WBlheemmqGa3KQhE1iSlxvX09vlKmmiDGsmYOtn6K8h768rKuRpz7JC8izWXNUtrBWtb3DhsKqLbaywMiVrGCq7n5QxaqN2yrNxNFOgpHko7LQsXO7/I7oK+q9r9CG4L4LRy9NgBkqAOhqJM7fJBY3ZPoDWBfPzV4pejIq5K/3QYxltG0Bowc8WIQcN2qtQ3bRthyXtFsV29UW0kOmqIMuVKYQxVTpLHqGM1NCFtwnGILCFInx6PSgx579bEkq2QykjolOOfhiKRXtlKzmrTO155YuUSFKYrsc9mRu26KieKfUe1cqM2EttaoMrQWs1VVslZv+84DaT2stDHwTjo6qLrN2viMQFNvu0kV9++x389Wr4Juk7lv2HyqWNcNyDezKNcrobM4zRL2BqhGsY7ayhhLUwhrjsmiqQ94fxQZ1S57VyXTdLa+kJY6khLjElEEm/29rpTQ2moI1RLr3rba2O7ozVCLCxsKqTHT5Vjfgvr+PTnhq5/9Tv+/dVzzh/nD2CAAg74w38EHohgggouyGCDDj7YoIEQTkhhgAUAACwAAAAAoAA8AID///8AAAAC/4SPqcvtD+MLstqLs968+w+G4kiW5plQ6Mq27gvH8kzX9o3n+r6paeXjCXXBofGkKh6XNCXzaXGipNAd1eBLXrLYqvegVVw1428mUAZ31xM2JG32oOfoaLsRDNe78BedPvUHKEZIsUcIkDaI0LciuBh1iPf4h5i3EMYgybiJQ9kpMTchClbphonlpMXFWtfIYioHykklKcp1umZ4p5aUGUP6FgEpNvvDyaiWqLxl6LzcFOwgrUlN+xuamOebjAGIC2NdbVxaK162twuNh6mq7SneTp46G398D62+voUf3WhfTgpAXe60FVGnR1c1ZsDmpXBoUF48PQn5OBO4T2GwV/8kNgoq5vDcp2y18mWc9oPjiE8fA46yxpLUlSwyNTJU5uuQShAxiU18BDIgQH0K+XTrhapfQ5G2PLJ82Glgt4LLsLnECa+e054+ISI9lsnqu3xUs05rSilouZtKkVUlW+roN6kyhm5qKZFen1W5TJ5127aG3YNSZdIdZvRom2dGBkNFl87r1FMFwW3bt9MEMVpqz7qSrOnk4sSXjvyMGhIoSnZnxlqssnmzQcgjQyOyGfjWLTaZNUuLde3N57RYe3geDqXnJNo5VRtP2u6rXyK1xwlXBXy17cmUdzFunD0vr0mIF+IrPShdnOW9Syg56Oa76PURh2A839406CnbQ+Urp0/ffwCGo92ABs53YIIKLshggw4+aB+EBgooYYUWXohhhhpuyGGHHgpRAAAsAAAAAKAAPACA////AAAAAv+Ej6nL7Q+jnLTai7PevPsPhuJIllhgpurKtu4Lx/JM1/aN5zqDIv0ODApzv0SxOEwqjctm48g0IBVTp7MqBUGtrh72MP3yFl5usxoQO34otfmS7sQBYbLv/Umr9Xw7D7sVAQjE12eh91BYOEbXyEZFh0g21xZFpChZYfiHuYkGdue35pWJ0znn47ZJVaqYBYH6+ipWSSuzOBrL+aSbChrVNhgqmhXXC1PKe2y0HOn2SymFWiaxbPxsspoLmyzdnBiN+OnI7Cv7+9KtzH2sjd0Y+WQJWVz8TqKdq9quPkYKmulRonis6iH7xgqhs0nYHgmUZQwerHL3SvRbpy9MPmL/6CZBnCWRnEEaAV0lRIOJWSdeHaXFC1brnMuQC+etOGUSjCGcunhOowClZy9xwGSy8NkNKS6dlHKifDlMosCfQY0e5Dd0pcpUQtuBqwQQUplxNzY6Q7KUIZufQH09pRnT0UOaV7dx3be2YblQaBnSJVvjYk2meL3dq2OTHjUmFY9+S6qwj1l6iRWeFdnyEq2seGFqeFenb8/EXS5CjnztC9pBZBFjZqyjX77JhAVH3RsW3Sewi2OfBoT61Amr5v7otLdjVVqu7Hgeb0uXmEaCvnEqq2gdKODXs2K5Diz8eoac4wcC9E687PJdHCzLgQ2vsRL3RzvqlY9nhjVL2/OfK5nIV3r+DXgIgfnpZSCB+CU4xIIMPghhhBJOSGGFFl6IYYYabshhhx5OWAAALAAAAACgADwAgP///wAAAAL/hI+py+0Po5y02ouz3rz7D4biSJbmiaaqFjjtCsfyTNf2jTNvzvfx7gsKh0KgC2QkKhfJpbPTlEQrrenTt6uOAtYrjpvoHr0yMMWshYgBySx5y40bX1Gz+kF3s98kuX9qt6fDloYXOPj1t4ah+Dd2ANiQVWiwCNN4OBEnuQnpxwQZVhlKNWq5gnkalukJSIcwV1nV1KlKWvPpIafD+tg2Kqsp6ilI0xmxtqugLHzYCxRZXAs8w2yYzGrdLF1sKm31uteLOr58zEmbWXdLCrY+TMuNe34tpk1oS+wuGHsG2n2pHBOB+NrcO7MpTcJg1AjJyneCnhqC+FY1AmWwITB3/7P+idpn45iigQTppVoIzRssfSu17JulzqFGFCe1HYRlTdlISabyOJxmaBlAYzXVSSyY0yhFc3YorRQnMc9SONlM6jyJ017DSewK+Xw5M8hNm0VzVcRjDio7hix/PYUY4mgrpo4sPtSadugwYt+E+p0HTmm5XTeF4RyI6K/HMoMFT4Qp5Sk3p0JTMtTDQ+5Duo/P9lHsRmpHLJqPam5VWPE/y7z4fWSbqI7pkql0UWNdmW+RqHJT38X06DWyxHDJBTJr0R4a4GEXj6GEWUlNF7SdIRfx7lbxErWpKw98Iftala1J+77Lh1e4venPRwwOb/uV07iutUsvZSrNxDJ14yx/089/AhqWgXwD5mDggQrmk6CCDj4IYYQHNihhhRYKSOGFGm7IYYcefihEAQAsAAAAAKAAPACA////AAAAAv+Ej6nL7Q+jnLTai7PeIPAPhuJIluaJpurKll4Lx/JM1/aN5/rO9/4PDHZaL0NRGDyClEOk88C0RKHPqhEVmFpt2uaH2d3GitmwwoxAiyvZh1mp9p4TcVi5jGk77vj9tX8FpRfYANhRZ8dnKLF4ptgYqAXm1+WBqPII6TbIkMlH2YRmWUjn87lxV2ioWJrmSEbINnp0uaSZ9narCxdKN3nIGAqLcyvI2XmMe0lL1ZzaasTrJ/O8VxwtmeyI7Ypt+e0sN7dQK3JtDFGtXH5I1gbeTc4sfqNunatt34k+B/cyBWaUHHYczhnDJw/RsEGcogiU5yvHKn36XiXU1g1exnb/qfQ8BBYwEkENfTz5ynbqIKtmQ4b1Wvnnz795Mr2MvOAJJsd1j07mZEmlIUOG4pi5JDdD506VOe096/krUjx32xqqqgdJXdN1XLtGw9WvKr+j+7Bi1JrSIj8KDgfGgibtIdlElYRiPLg2mJSxV4EUm3h3rMFxgP4BK0vzXVQaf+0iXKp3WstSVtPeJNHYH75vtdoWzZj4rI6K3JSlwzM4Xr9Zb1nOBGvq7CLSPANDizA3ZmskFBvRZpoWC1XVn0c3dWib409UkoAernIcWa7av1NcphvcZwalE+rMjiymOqPrsQzzdb4mIW82u9MnQX/avfyNpKzNd+8Z9/397fmnIb9Jnn8sACRggQYeiGCCCi7IYINvNAhhhDwEKGGFFlpRAAAsAAAAAKAAPACA////AAAAAv+Ej6nL7Q+jnLTai7PeNfAPhuJIluZJeejKtu4Lx/JM1/aN5/rO9/6tOgR/xNqwiEwqlwvPkQnNPJ9RpJMVyCK0VduRqhmCgdky91QOG86g4Fhmjr8f7KZ8DrhSVXhHvz9yl4Yx2CAYt5XA19SxhNhWp3BoxnCmdaVIl7e2uVnoFblBWfmZ57TnxmkqlJop2ZozGhGqWLpFm8i6yHm6Bmioyhtja0hcO2Ys6Su7ezq46+v6uyILUU0Kds242unGdQkuDNyTjG1NrH3+LeSZawpd3GmEa06HTi+//KUf3CwmX2caiUJ37OB7Z1Bgr1cLXeVaKJDapGvpjjGsaHFfNDb/ow4mwjRsoq1kBW8dGgfrHR9vwuBh4hjMxaNjXz5NpHky5qVMIB9+7LmNHQyMpUSW1GXyWT+dHwGyA9rN57w3RSclNWlnFs9aT1FKI0M1kpxiYjx6gppvCkKu/FjhKDeynMq2KUitZausHRG4YuWuxShVqLu8NZ3azfeCaN+Dz8yeRbxxJ6+RWt/SSueXkt9Gfqy59aGtYuajlSsJ3qona5FqM2mqA5yioVdxk3+IJIvnphpuWx+bjsrDqh/GRkUpS/Ovi67No5OODYFWOQfYw6m3Qdr1tHTrnk3AMyxdwuZYyR2G7xKd83kmufOufy8FPpSUeH/Lv+8e/3b9/CdEF+zPHoACDhgggfz9Z+BbCS7IYIMOLlgAACwAAAAAoAA8AID///8AAAAC/4SPqcvtD6OctNqLs968+w+GRyCW5olOZMq27gvH8jjXdriu987Tht4LCofEovGITCqXzOYHCIA6px6SlIpV5BgB3TVL6X5nUiv4KU7bxlx2K62uiB/wereNArpr9rn87tAH1+a1UZgAGNUjuLcQ5+g38oh4Z1fVSDYJCaGJEKnCmMgZNcaGiSNKuPdJeSr5OCgZhqjoU/vSqcUK+ZVLt6vW50indQuzS8iJ7BuY+srYYHVoy4fMq+xM6vpjHcsNPExN62LNu5rNrKquW1asaBb+lr3eXFYHWrr8WfoTFGnZ6herUALptZoWzdiaUPv03fPE0CDEeZr0bOHGg2FDP+YRJ07sNk9btJD9jnj7+FGjRXT5Wo7kB1HhDV+TBLHz+KcXSJIlm2UyJeokuxzlJD4zB++dDz3+SG48R5TnzWRUZwkp+hTbNwvlusJSKtPYNhBYUxX9Jm3sTp1OlzAbKFUY2bUYL5oldowi3LgP0bgUB5ZU2IXOOqVDC9BQyH3jLhqpmeusNoIm4iS9NXZwZcpT6z3rOxddz02ZS0Azik8yhmV4Hwsd2qG0CMdnAg45ZcYLU3dOpF4FzKW28JK5Rw8/jjy58uU4mDvX/JwK7uhZZFMvYuq69u2PuXv/Dj78MfHkyz8vAAAsAAAAAKAAPACA////AAAAAv+Ej6nL7Q+jnLTai7PevPsPhuJIluaJpurKtm4YBO9MXzJw1/rO9/6X+wlfwaGxFyzijkyYsgmNSqfUKi/3PGStXEX2JtuyYuTYibwTY6/ldqmNfphHSe2SDZ9b4o08fMEnFlFntwRW49bBx+CXmIDmx6Fn8FWIsig56YVpponTWAZB+HgnuBI6OIiJsCrn+DnZesfaJLtpigro6boL2loJOJPLi7sLa/po7GtryShsrAutpcx8+zV87EVLOR18Kn0r+gtuzThOvo03jU1Jzp49Yfs+T8o9e68C2Zjs7pknIesdvGZhvNFYtkjgOk2++gR8yLCZJWRv2GGD+OrYvnDo5rYwKygR3zdqsQI1ZFVyHjR5eoq4BJmGZRKEGcd1vBZrYch29tQ5fBmJH0qK634adZZOm4uP/jIOBVONYzSjoz6hRCJtlcKiAwGSxHmojxGFWqPGibrpJ9hSPUvNIWpC5lRisJx4ZAhTKdZe58T9ASF3Z73BRDhh9LvVxt2zIGfqRbTsJuJ/ZwwXdOoAbqaNHSdzFsHpqmAflDP3e/sZMMC2XaLhuomOhBKPXBKvBiLHEOHWnYdcY22QN1cpszULP448OYWqo5U7fw49unTj0qtbJ520+fXt3Lt7TxP8u/jx5MubPz+iAAAsAAAAAKAAPACA////AAAAAv+Ej6nL7Q+jnLTai7PevPsPhuJIluaJpurKtu4Lx3ISzPbN1fgu60Cg89mEPBaxiEwqf0vcsQkNPZPTKElYdU2zVgt3uPh2JVlszKwCihFrCtDgO7ZR6rj3/ajXIeo0XDH3EfSmF0SG51CoGIZXeFHG9IOoRRipsZeoqMeoOYmBWBM4UknD4MlZ1scWKucoqXrAxQr4NzNraArboAt4mocZq7pYusr0JLpRNYnFy5kZCLza6ZsHFvtHSkMtvdX82w28SQs3WG15VVu5TP4Vze3m/Xoafx12E4p9Hry9nwsd744dpF36jEQq14sfO39z6AWUF6FRPYMTJdU6R09gK3H/fKg9hJiJFrIOt+IMA6nNFbeTCcG51EbGlkWYhsRNm3fz2DaHCjFa2yNnpsacG1eCY4i0YL2RUl5dA4VLnsp+0hglbclmn52FPrOuMAkq4cpnzP4p29mTiFoYUS9e3QW1Z0q4x5yOs4TmjLCsbVHS1VoBoGB+dZkKwhc0rF2yXA977DPLWGRjtgZF7duYrmUpaNcq3urEq+SN7QhlfNT5oEW5Mlc/fevPL52AoLMVsXm29LTZn2d6VqplMauj34Z+zBEOI+t7FQse1zwV3d28TvBZxZohegvEoSekMixaL3Dm4c+OCRb+vHrv5qw3J78+R/z59OsvAW8fCf786/fzGs/v33/WCEhggQZ6cWCCCi7IYIMOPghhggUAADs=".strip().replace("\n", "")


def create_task(api_key: str, body_b64: str, website_url: Optional[str] = None) -> dict:
    """Crea y resuelve ImageToTextTask (módulo module_002) mediante HTTP POST."""
    payload = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "module": "module_002",
            "body": body_b64,
        },
    }
    if website_url:
        payload["task"]["websiteURL"] = website_url
    
    headers = {"Content-Type": "application/json"}
    r = requests.post(API_URL, json=payload, headers=headers, timeout=30)
    r.raise_for_status()
    return r.json()


def file_to_base64(path: str) -> str:
    """Lee el archivo de imagen y lo convierte a base64."""
    with open(path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode("utf-8").replace("\n", "")


def main():
    print("=" * 70)
    print("Demo: Módulo 'module_002' - ImageToTextTask")
    print("Precisión: 95% | Última actualización: 2025-12-02")
    print("=" * 70)
    
    # Leer API key desde .env o variable de entorno
    api_key = os.getenv("CAPSOLVER_API_KEY")
    if not api_key:
        print("\n❌ ERROR: Define CAPSOLVER_API_KEY")
        print("   Opción 1: Crea archivo .env con CAPSOLVER_API_KEY=tu_key")
        print("   Opción 2: En PowerShell: $env:CAPSOLVER_API_KEY = 'TU_API_KEY'")
        sys.exit(1)
    
    print("\n📡 Método de conexión: HTTP (requests)")
    print(f"🔑 API Key: {api_key[:20]}...")
    
    # Preguntar al usuario si quiere usar imagen de ejemplo o cargar una propia
    print("\n📷 Opciones de imagen:")
    print("  1. Usar imagen de ejemplo embebida (recomendado para pruebas)")
    print("  2. Cargar mi propia imagen")
    
    choice = input("\nElige una opción (1 o 2) [1]: ").strip() or "1"
    
    if choice == "1":
        print("\n✅ Usando imagen de ejemplo embebida del módulo module_002...")
        body_b64 = EXAMPLE_IMAGE_BASE64
    else:
        image_path = input("Ingresa la ruta a tu imagen: ").strip()
        if not os.path.exists(image_path):
            print(f"❌ No se encontró la imagen: {image_path}")
            sys.exit(1)
        print(f"\n📂 Leyendo imagen desde: {image_path}")
        body_b64 = file_to_base64(image_path)
    
    print(f"📦 Tamaño base64: {len(body_b64)} caracteres")
    print("\n🔄 Enviando petición a CapSolver API...")
    
    try:
        solution = create_task(api_key, body_b64)
        
        # Mostrar resultado
        print("\n" + "=" * 70)
        if solution.get("errorId", 1) == 0:
            print("✅ SOLUCIÓN ENCONTRADA")
            print("=" * 70)
            sol = solution.get("solution") or {}
            text = sol.get("text") or solution.get("text") or "N/A"
            print(f"\n📝 Texto reconocido: {text}")
            print(f"\n🆔 Task ID: {solution.get('taskId', 'N/A')}")
        else:
            print("⚠️ ERROR EN LA RESPUESTA")
            print("=" * 70)
            print(json.dumps(solution, indent=2, ensure_ascii=False))
    
    except Exception as exc:
        print(f"\n❌ Error al crear la tarea: {exc}")
        sys.exit(1)
    
    print("\n" + "=" * 70)
    print("Demo completado")
    print("=" * 70)


if __name__ == "__main__":
    main()
