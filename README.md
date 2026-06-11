data --> raw/        -> original downloaded data
        interim/    -> partially cleaned/transformed data
        processed/  -> final cleaned data ready for modeling

src --> components/ -> ingestion, validation, transformation, training
        entity/     -> dataclasses/config objects
        pipeline/   -> training and prediction workflows

.github --> workflows/ -> GitHub Actions CI/CD files
