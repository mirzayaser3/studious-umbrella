# Terraform fundamentals without cloud credentials

Demonstrates validated input variables, local values, and outputs with no provider or cloud bill.

```bash
terraform init
terraform fmt -check
terraform validate
terraform apply -auto-approve
terraform output resource_tags
```

Try `terraform apply -var='project_name=my-demo'`. No infrastructure is created; this example demonstrates Terraform evaluation before adding a real provider and infrastructure.
