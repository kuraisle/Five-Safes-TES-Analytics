from sqlalchemy import select

from omop.tables import Measurement


## This is a sample query to get some measurement data to do some analysis on, for a given concept id
usr_qry = (
    select(Measurement.c.value_as_number)
    .where(Measurement.c.concept_id == 3037532)
    .where(Measurement.c.value_as_number != None)
    .cte("user_query")
)

# This is a sample query to get some paired data to do some analysis on, for a given concept id

x_values = (
    select(Measurement.c.person_id, Measurement.c.measurement_date, Measurement.c.value_as_number.label('x'))
    .where(Measurement.c.measurement_concept_id == 3037532)
    .where(Measurement.c.value_as_number != None)
    .cte("x_values")
)

y_values = (
    select(Measurement.c.person_id, Measurement.c.measurement_date, Measurement.c.value_as_number.label('y'))
    .where(Measurement.c.measurement_concept_id == 3025315)
    .where(Measurement.c.value_as_number != None)
    .cte("y_values")
)

paired_data = (
    select(x_values.c.x, y_values.c.y)
    .select_from(
        x_values.join(
            y_values,
            (x_values.c.person_id == y_values.c.person_id) &
            (x_values.c.measurement_date == y_values.c.measurement_date)
        )
    ).cte("paired_data")
)

## This is a sample query to get some data for a contingency table
contingency_qry = """SELECT 
  g.concept_name AS gender_name,
  r.concept_name AS race_name,
  COUNT(*) AS n
FROM person p
JOIN concept g ON p.gender_concept_id = g.concept_id
JOIN concept r ON p.race_concept_id = r.concept_id
WHERE p.race_concept_id IN (38003574, 38003584)
GROUP BY 
  g.concept_name,
  r.concept_name
ORDER BY 
  g.concept_name,
  r.concept_name;"""


analysis_queries = {
    'mean': """SELECT
  COUNT(value_as_number) AS n,
  SUM(value_as_number) AS total
FROM user_query;""",
    
    'variance': """SELECT
  COUNT(value_as_number) AS n,
  SUM(value_as_number*value_as_number) AS sum_x2,
  SUM(value_as_number) AS total
FROM user_query;\n""",

    'PMCC': """SELECT
  COUNT(*) AS n,
  SUM(x) AS sum_x,
  SUM(y) AS sum_y,
  SUM(x * x) AS sum_x2,
  SUM(y * y) AS sum_y2,
  SUM(x * y) AS sum_xy
FROM paired_data;\n"""

}

#analysis_type = "mean"
#qry = usr_qry + analysis_queries[analysis_type]


#analysis_type = "PMCC"
#qry = usr_qry_2 + analysis_queries[analysis_type]

analysis_type = "contingency"
qry = contingency_qry

print(qry)
