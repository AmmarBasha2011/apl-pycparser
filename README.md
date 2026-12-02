# مكتبة pycparser للغة APL

محلل لغة C. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pycparser`.

## التثبيت

```
عمار مكتبة تحميل pycparser
```

أو من داخل مشروعك:

```apl
استورد pycparser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pycparser`، فلازم تكون متسطبة:

```
pip install pycparser
```

## الكلمات اللي بتضيفها

**200 عنصراً عربياً** (الدوال: 200، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_سي_بارسر_است_ترانسفورمس_فيكس_اتوميك_سبيسيفيرس` | `pycparser.ast_transforms.fix_atomic_specifiers` | دالة |
| `باي_سي_بارسر_است_ترانسفورمس_فيكس_سويتش_كاسيس` | `pycparser.ast_transforms.fix_switch_cases` | دالة |
| `باي_سي_بارسر_بارس_ملف` | `pycparser.parse_file` | دالة |
| `باي_سي_بارسر_بريبروسيس_ملف` | `pycparser.preprocess_file` | دالة |
| `باي_سي_بارسر_ك_است_ID` | `pycparser.c_ast.ID` | دالة |
| `باي_سي_بارسر_ك_است_ID_تشيلدرين` | `pycparser.c_ast.ID.children` | دالة |
| `باي_سي_بارسر_ك_است_اتحاد` | `pycparser.c_ast.Union` | دالة |
| `باي_سي_بارسر_ك_است_اتحاد_تشيلدرين` | `pycparser.c_ast.Union.children` | دالة |
| `باي_سي_بارسر_ك_است_اتريبوت` | `pycparser.c_ast.Attribute` | دالة |
| `باي_سي_بارسر_ك_است_اتريبوت_تشيلدرين` | `pycparser.c_ast.Attribute.children` | دالة |
| `باي_سي_بارسر_ك_است_اتريبوت_ديكلاراتيون` | `pycparser.c_ast.AttributeDeclaration` | دالة |
| `باي_سي_بارسر_ك_است_اتريبوت_ديكلاراتيون_تشيلدرين` | `pycparser.c_ast.AttributeDeclaration.children` | دالة |
| `باي_سي_بارسر_ك_است_اتريبوت_سبيسيفير` | `pycparser.c_ast.AttributeSpecifier` | دالة |
| `باي_سي_بارسر_ك_است_اتريبوت_سبيسيفير_تشيلدرين` | `pycparser.c_ast.AttributeSpecifier.children` | دالة |
| `باي_سي_بارسر_ك_است_اتريبوتيد_ستاتيمينت` | `pycparser.c_ast.AttributedStatement` | دالة |
| `باي_سي_بارسر_ك_است_اتريبوتيد_ستاتيمينت_تشيلدرين` | `pycparser.c_ast.AttributedStatement.children` | دالة |
| `باي_سي_بارسر_ك_است_اتريبوتيد_نوع` | `pycparser.c_ast.AttributedType` | دالة |
| `باي_سي_بارسر_ك_است_اتريبوتيد_نوع_تشيلدرين` | `pycparser.c_ast.AttributedType.children` | دالة |
| `باي_سي_بارسر_ك_است_اري_ديسيجناتور` | `pycparser.c_ast.ArrayDesignator` | دالة |
| `باي_سي_بارسر_ك_است_اري_ديسيجناتور_تشيلدرين` | `pycparser.c_ast.ArrayDesignator.children` | دالة |
| `باي_سي_بارسر_ك_است_اري_ديكل` | `pycparser.c_ast.ArrayDecl` | دالة |
| `باي_سي_بارسر_ك_است_اري_ديكل_تشيلدرين` | `pycparser.c_ast.ArrayDecl.children` | دالة |
| `باي_سي_بارسر_ك_است_اري_ريف` | `pycparser.c_ast.ArrayRef` | دالة |
| `باي_سي_بارسر_ك_است_اري_ريف_تشيلدرين` | `pycparser.c_ast.ArrayRef.children` | دالة |
| `باي_سي_بارسر_ك_است_اسيجنمينت` | `pycparser.c_ast.Assignment` | دالة |
| `باي_سي_بارسر_ك_است_اسيجنمينت_تشيلدرين` | `pycparser.c_ast.Assignment.children` | دالة |
| `باي_سي_بارسر_ك_است_افتراضي` | `pycparser.c_ast.Default` | دالة |
| `باي_سي_بارسر_ك_است_افتراضي_تشيلدرين` | `pycparser.c_ast.Default.children` | دالة |
| `باي_سي_بارسر_ك_است_اليجناس` | `pycparser.c_ast.Alignas` | دالة |
| `باي_سي_بارسر_ك_است_اليجناس_تشيلدرين` | `pycparser.c_ast.Alignas.children` | دالة |
| `باي_سي_بارسر_ك_است_بارام_قائمة` | `pycparser.c_ast.ParamList` | دالة |
| `باي_سي_بارسر_ك_است_بارام_قائمة_تشيلدرين` | `pycparser.c_ast.ParamList.children` | دالة |
| `باي_سي_بارسر_ك_است_بتر_ديكل` | `pycparser.c_ast.PtrDecl` | دالة |
| `باي_سي_بارسر_ك_است_بتر_ديكل_تشيلدرين` | `pycparser.c_ast.PtrDecl.children` | دالة |
| `باي_سي_بارسر_ك_است_براجما` | `pycparser.c_ast.Pragma` | دالة |
| `باي_سي_بارسر_ك_است_براجما_تشيلدرين` | `pycparser.c_ast.Pragma.children` | دالة |
| `باي_سي_بارسر_ك_است_بريك` | `pycparser.c_ast.Break` | دالة |
| `باي_سي_بارسر_ك_است_بريك_تشيلدرين` | `pycparser.c_ast.Break.children` | دالة |
| `باي_سي_بارسر_ك_است_بيت_صحيح_نوع` | `pycparser.c_ast.BitIntType` | دالة |
| `باي_سي_بارسر_ك_است_بيت_صحيح_نوع_تشيلدرين` | `pycparser.c_ast.BitIntType.children` | دالة |
| `باي_سي_بارسر_ك_است_بيناري_وب` | `pycparser.c_ast.BinaryOp` | دالة |
| `باي_سي_بارسر_ك_است_بيناري_وب_تشيلدرين` | `pycparser.c_ast.BinaryOp.children` | دالة |
| `باي_سي_بارسر_ك_است_تيبيديف` | `pycparser.c_ast.Typedef` | دالة |
| `باي_سي_بارسر_ك_است_تيبيديف_تشيلدرين` | `pycparser.c_ast.Typedef.children` | دالة |
| `باي_سي_بارسر_ك_است_تيبينام` | `pycparser.c_ast.Typename` | دالة |
| `باي_سي_بارسر_ك_است_تيبينام_تشيلدرين` | `pycparser.c_ast.Typename.children` | دالة |
| `باي_سي_بارسر_ك_است_تيرناري_وب` | `pycparser.c_ast.TernaryOp` | دالة |
| `باي_سي_بارسر_ك_است_تيرناري_وب_تشيلدرين` | `pycparser.c_ast.TernaryOp.children` | دالة |
| `باي_سي_بارسر_ك_است_جوتو` | `pycparser.c_ast.Goto` | دالة |
| `باي_سي_بارسر_ك_است_جوتو_تشيلدرين` | `pycparser.c_ast.Goto.children` | دالة |
| `باي_سي_بارسر_ك_است_جينيريك_اسوسياتيون` | `pycparser.c_ast.GenericAssociation` | دالة |
| `باي_سي_بارسر_ك_است_جينيريك_اسوسياتيون_تشيلدرين` | `pycparser.c_ast.GenericAssociation.children` | دالة |
| `باي_سي_بارسر_ك_است_جينيريك_سيليكتيون` | `pycparser.c_ast.GenericSelection` | دالة |
| `باي_سي_بارسر_ك_است_جينيريك_سيليكتيون_تشيلدرين` | `pycparser.c_ast.GenericSelection.children` | دالة |
| `باي_سي_بارسر_ك_است_دو_وهيل` | `pycparser.c_ast.DoWhile` | دالة |
| `باي_سي_بارسر_ك_است_دو_وهيل_تشيلدرين` | `pycparser.c_ast.DoWhile.children` | دالة |
| `باي_سي_بارسر_ك_است_ديكل` | `pycparser.c_ast.Decl` | دالة |
| `باي_سي_بارسر_ك_است_ديكل_تشيلدرين` | `pycparser.c_ast.Decl.children` | دالة |
| `باي_سي_بارسر_ك_است_ديكل_قائمة` | `pycparser.c_ast.DeclList` | دالة |
| `باي_سي_بارسر_ك_است_ديكل_قائمة_تشيلدرين` | `pycparser.c_ast.DeclList.children` | دالة |
| `باي_سي_بارسر_ك_است_ريتورن` | `pycparser.c_ast.Return` | دالة |
| `باي_سي_بارسر_ك_است_ريتورن_تشيلدرين` | `pycparser.c_ast.Return.children` | دالة |
| `باي_سي_بارسر_ك_است_ستاتيك_اسيرت` | `pycparser.c_ast.StaticAssert` | دالة |
| `باي_سي_بارسر_ك_است_ستاتيك_اسيرت_تشيلدرين` | `pycparser.c_ast.StaticAssert.children` | دالة |
| `باي_سي_بارسر_ك_است_ستروكت` | `pycparser.c_ast.Struct` | دالة |
| `باي_سي_بارسر_ك_است_ستروكت_تشيلدرين` | `pycparser.c_ast.Struct.children` | دالة |
| `باي_سي_بارسر_ك_است_ستروكت_ريف` | `pycparser.c_ast.StructRef` | دالة |
| `باي_سي_بارسر_ك_است_ستروكت_ريف_تشيلدرين` | `pycparser.c_ast.StructRef.children` | دالة |
| `باي_سي_بارسر_ك_است_سويتش` | `pycparser.c_ast.Switch` | دالة |
| `باي_سي_بارسر_ك_است_سويتش_تشيلدرين` | `pycparser.c_ast.Switch.children` | دالة |
| `باي_سي_بارسر_ك_است_فور` | `pycparser.c_ast.For` | دالة |
| `باي_سي_بارسر_ك_است_فور_تشيلدرين` | `pycparser.c_ast.For.children` | دالة |
| `باي_سي_بارسر_ك_است_فونك_استدعاء` | `pycparser.c_ast.FuncCall` | دالة |
| `باي_سي_بارسر_ك_است_فونك_استدعاء_تشيلدرين` | `pycparser.c_ast.FuncCall.children` | دالة |
| `باي_سي_بارسر_ك_است_فونك_ديف` | `pycparser.c_ast.FuncDef` | دالة |
| `باي_سي_بارسر_ك_است_فونك_ديف_تشيلدرين` | `pycparser.c_ast.FuncDef.children` | دالة |
| `باي_سي_بارسر_ك_است_فونك_ديكل` | `pycparser.c_ast.FuncDecl` | دالة |
| `باي_سي_بارسر_ك_است_فونك_ديكل_تشيلدرين` | `pycparser.c_ast.FuncDecl.children` | دالة |
| `باي_سي_بارسر_ك_است_كاس` | `pycparser.c_ast.Case` | دالة |
| `باي_سي_بارسر_ك_است_كاس_تشيلدرين` | `pycparser.c_ast.Case.children` | دالة |
| `باي_سي_بارسر_ك_است_كاست` | `pycparser.c_ast.Cast` | دالة |
| `باي_سي_بارسر_ك_است_كاست_تشيلدرين` | `pycparser.c_ast.Cast.children` | دالة |
| `باي_سي_بارسر_ك_است_كومباوند` | `pycparser.c_ast.Compound` | دالة |
| `باي_سي_بارسر_ك_است_كومباوند_تشيلدرين` | `pycparser.c_ast.Compound.children` | دالة |
| `باي_سي_بارسر_ك_است_كومباوند_ليتيرال` | `pycparser.c_ast.CompoundLiteral` | دالة |
| `باي_سي_بارسر_ك_است_كومباوند_ليتيرال_تشيلدرين` | `pycparser.c_ast.CompoundLiteral.children` | دالة |
| `باي_سي_بارسر_ك_است_كونتينوي` | `pycparser.c_ast.Continue` | دالة |
| `باي_سي_بارسر_ك_است_كونتينوي_تشيلدرين` | `pycparser.c_ast.Continue.children` | دالة |
| `باي_سي_بارسر_ك_است_كونستانت` | `pycparser.c_ast.Constant` | دالة |
| `باي_سي_بارسر_ك_است_كونستانت_تشيلدرين` | `pycparser.c_ast.Constant.children` | دالة |
| `باي_سي_بارسر_ك_است_لابيل` | `pycparser.c_ast.Label` | دالة |
| `باي_سي_بارسر_ك_است_لابيل_تشيلدرين` | `pycparser.c_ast.Label.children` | دالة |
| `باي_سي_بارسر_ك_است_ملف_AST` | `pycparser.c_ast.FileAST` | دالة |
| `باي_سي_بارسر_ك_است_ملف_AST_تشيلدرين` | `pycparser.c_ast.FileAST.children` | دالة |
| `باي_سي_بارسر_ك_است_ناميد_ينيتياليزير` | `pycparser.c_ast.NamedInitializer` | دالة |
| `باي_سي_بارسر_ك_است_ناميد_ينيتياليزير_تشيلدرين` | `pycparser.c_ast.NamedInitializer.children` | دالة |
| `باي_سي_بارسر_ك_است_نود` | `pycparser.c_ast.Node` | دالة |
| `باي_سي_بارسر_ك_است_نود_تشيلدرين` | `pycparser.c_ast.Node.children` | دالة |
| `باي_سي_بارسر_ك_است_نود_شو` | `pycparser.c_ast.Node.show` | دالة |
| `باي_سي_بارسر_ك_است_نود_فيسيتور` | `pycparser.c_ast.NodeVisitor` | دالة |
| `باي_سي_بارسر_ك_است_نود_فيسيتور_جينيريك_فيسيت` | `pycparser.c_ast.NodeVisitor.generic_visit` | دالة |
| `باي_سي_بارسر_ك_است_نود_فيسيتور_فيسيت` | `pycparser.c_ast.NodeVisitor.visit` | دالة |
| `باي_سي_بارسر_ك_است_نوع_ديكل` | `pycparser.c_ast.TypeDecl` | دالة |
| `باي_سي_بارسر_ك_است_نوع_ديكل_تشيلدرين` | `pycparser.c_ast.TypeDecl.children` | دالة |
| `باي_سي_بارسر_ك_است_نوع_من` | `pycparser.c_ast.TypeOf` | دالة |
| `باي_سي_بارسر_ك_است_نوع_من_تشيلدرين` | `pycparser.c_ast.TypeOf.children` | دالة |
| `باي_سي_بارسر_ك_است_وناري_وب` | `pycparser.c_ast.UnaryOp` | دالة |
| `باي_سي_بارسر_ك_است_وناري_وب_تشيلدرين` | `pycparser.c_ast.UnaryOp.children` | دالة |
| `باي_سي_بارسر_ك_است_وهيل` | `pycparser.c_ast.While` | دالة |
| `باي_سي_بارسر_ك_است_وهيل_تشيلدرين` | `pycparser.c_ast.While.children` | دالة |
| `باي_سي_بارسر_ك_است_يدينتيفير_نوع` | `pycparser.c_ast.IdentifierType` | دالة |
| `باي_سي_بارسر_ك_است_يدينتيفير_نوع_تشيلدرين` | `pycparser.c_ast.IdentifierType.children` | دالة |
| `باي_سي_بارسر_ك_است_يف` | `pycparser.c_ast.If` | دالة |
| `باي_سي_بارسر_ك_است_يف_تشيلدرين` | `pycparser.c_ast.If.children` | دالة |
| `باي_سي_بارسر_ك_است_يكسبر_قائمة` | `pycparser.c_ast.ExprList` | دالة |
| `باي_سي_بارسر_ك_است_يكسبر_قائمة_تشيلدرين` | `pycparser.c_ast.ExprList.children` | دالة |
| `باي_سي_بارسر_ك_است_يليبسيس_بارام` | `pycparser.c_ast.EllipsisParam` | دالة |
| `باي_سي_بارسر_ك_است_يليبسيس_بارام_تشيلدرين` | `pycparser.c_ast.EllipsisParam.children` | دالة |
| `باي_سي_بارسر_ك_است_يمبتي_ستاتيمينت` | `pycparser.c_ast.EmptyStatement` | دالة |
| `باي_سي_بارسر_ك_است_يمبتي_ستاتيمينت_تشيلدرين` | `pycparser.c_ast.EmptyStatement.children` | دالة |
| `باي_سي_بارسر_ك_است_ينفيريد_نوع` | `pycparser.c_ast.InferredType` | دالة |
| `باي_سي_بارسر_ك_است_ينفيريد_نوع_تشيلدرين` | `pycparser.c_ast.InferredType.children` | دالة |
| `باي_سي_بارسر_ك_است_ينوم` | `pycparser.c_ast.Enum` | دالة |
| `باي_سي_بارسر_ك_است_ينوم_تشيلدرين` | `pycparser.c_ast.Enum.children` | دالة |
| `باي_سي_بارسر_ك_است_ينوميراتور` | `pycparser.c_ast.Enumerator` | دالة |
| `باي_سي_بارسر_ك_است_ينوميراتور_تشيلدرين` | `pycparser.c_ast.Enumerator.children` | دالة |
| `باي_سي_بارسر_ك_است_ينوميراتور_قائمة` | `pycparser.c_ast.EnumeratorList` | دالة |
| `باي_سي_بارسر_ك_است_ينوميراتور_قائمة_تشيلدرين` | `pycparser.c_ast.EnumeratorList.children` | دالة |
| `باي_سي_بارسر_ك_است_ينيت_قائمة` | `pycparser.c_ast.InitList` | دالة |
| `باي_سي_بارسر_ك_است_ينيت_قائمة_تشيلدرين` | `pycparser.c_ast.InitList.children` | دالة |
| `باي_سي_بارسر_ك_بارسير_C_بارسير` | `pycparser.c_parser.CParser` | دالة |
| `باي_سي_بارسر_ك_بارسير_C_بارسير_بارس` | `pycparser.c_parser.CParser.parse` | دالة |
| `باي_سي_بارسر_ك_بارسير_بارس_خطأ` | `pycparser.c_parser.ParseError` | دالة |
| `باي_سي_بارسر_ك_بارسير_كورد` | `pycparser.c_parser.Coord` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور` | `pycparser.c_generator.CGenerator` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_جينيريك_فيسيت` | `pycparser.c_generator.CGenerator.generic_visit` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت` | `pycparser.c_generator.CGenerator.visit` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ID` | `pycparser.c_generator.CGenerator.visit_ID` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اتحاد` | `pycparser.c_generator.CGenerator.visit_Union` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اتريبوت` | `pycparser.c_generator.CGenerator.visit_Attribute` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اتريبوت_ديكلاراتيون` | `pycparser.c_generator.CGenerator.visit_AttributeDeclaration` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اتريبوت_سبيسيفير` | `pycparser.c_generator.CGenerator.visit_AttributeSpecifier` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اتريبوتيد_ستاتيمينت` | `pycparser.c_generator.CGenerator.visit_AttributedStatement` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اتريبوتيد_نوع` | `pycparser.c_generator.CGenerator.visit_AttributedType` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اري_ديسيجناتور` | `pycparser.c_generator.CGenerator.visit_ArrayDesignator` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اري_ديكل` | `pycparser.c_generator.CGenerator.visit_ArrayDecl` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اري_ريف` | `pycparser.c_generator.CGenerator.visit_ArrayRef` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اسيجنمينت` | `pycparser.c_generator.CGenerator.visit_Assignment` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_افتراضي` | `pycparser.c_generator.CGenerator.visit_Default` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اليجناس` | `pycparser.c_generator.CGenerator.visit_Alignas` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_بارام_قائمة` | `pycparser.c_generator.CGenerator.visit_ParamList` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_بتر_ديكل` | `pycparser.c_generator.CGenerator.visit_PtrDecl` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_براجما` | `pycparser.c_generator.CGenerator.visit_Pragma` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_بريك` | `pycparser.c_generator.CGenerator.visit_Break` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_بيت_صحيح_نوع` | `pycparser.c_generator.CGenerator.visit_BitIntType` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_بيناري_وب` | `pycparser.c_generator.CGenerator.visit_BinaryOp` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_تيبيديف` | `pycparser.c_generator.CGenerator.visit_Typedef` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_تيبينام` | `pycparser.c_generator.CGenerator.visit_Typename` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_تيرناري_وب` | `pycparser.c_generator.CGenerator.visit_TernaryOp` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_جوتو` | `pycparser.c_generator.CGenerator.visit_Goto` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_جينيريك_اسوسياتيون` | `pycparser.c_generator.CGenerator.visit_GenericAssociation` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_جينيريك_سيليكتيون` | `pycparser.c_generator.CGenerator.visit_GenericSelection` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_دو_وهيل` | `pycparser.c_generator.CGenerator.visit_DoWhile` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ديكل` | `pycparser.c_generator.CGenerator.visit_Decl` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ديكل_قائمة` | `pycparser.c_generator.CGenerator.visit_DeclList` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ريتورن` | `pycparser.c_generator.CGenerator.visit_Return` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ستاتيك_اسيرت` | `pycparser.c_generator.CGenerator.visit_StaticAssert` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ستروكت` | `pycparser.c_generator.CGenerator.visit_Struct` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ستروكت_ريف` | `pycparser.c_generator.CGenerator.visit_StructRef` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_سويتش` | `pycparser.c_generator.CGenerator.visit_Switch` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_فور` | `pycparser.c_generator.CGenerator.visit_For` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_فونك_استدعاء` | `pycparser.c_generator.CGenerator.visit_FuncCall` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_فونك_ديف` | `pycparser.c_generator.CGenerator.visit_FuncDef` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_فونك_ديكل` | `pycparser.c_generator.CGenerator.visit_FuncDecl` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_كاس` | `pycparser.c_generator.CGenerator.visit_Case` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_كاست` | `pycparser.c_generator.CGenerator.visit_Cast` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_كومباوند` | `pycparser.c_generator.CGenerator.visit_Compound` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_كومباوند_ليتيرال` | `pycparser.c_generator.CGenerator.visit_CompoundLiteral` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_كونتينوي` | `pycparser.c_generator.CGenerator.visit_Continue` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_كونستانت` | `pycparser.c_generator.CGenerator.visit_Constant` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_لابيل` | `pycparser.c_generator.CGenerator.visit_Label` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ملف_AST` | `pycparser.c_generator.CGenerator.visit_FileAST` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ناميد_ينيتياليزير` | `pycparser.c_generator.CGenerator.visit_NamedInitializer` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_نوع_ديكل` | `pycparser.c_generator.CGenerator.visit_TypeDecl` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_نوع_من` | `pycparser.c_generator.CGenerator.visit_TypeOf` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_وناري_وب` | `pycparser.c_generator.CGenerator.visit_UnaryOp` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_وهيل` | `pycparser.c_generator.CGenerator.visit_While` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_يدينتيفير_نوع` | `pycparser.c_generator.CGenerator.visit_IdentifierType` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_يف` | `pycparser.c_generator.CGenerator.visit_If` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_يكسبر_قائمة` | `pycparser.c_generator.CGenerator.visit_ExprList` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_يليبسيس_بارام` | `pycparser.c_generator.CGenerator.visit_EllipsisParam` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_يمبتي_ستاتيمينت` | `pycparser.c_generator.CGenerator.visit_EmptyStatement` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ينفيريد_نوع` | `pycparser.c_generator.CGenerator.visit_InferredType` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ينوم` | `pycparser.c_generator.CGenerator.visit_Enum` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ينوميراتور` | `pycparser.c_generator.CGenerator.visit_Enumerator` | دالة |
| `باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ينيت_قائمة` | `pycparser.c_generator.CGenerator.visit_InitList` | دالة |
| `باي_سي_بارسر_ك_ليكسير_C_ليكسير` | `pycparser.c_lexer.CLexer` | دالة |
| `باي_سي_بارسر_ك_ليكسير_C_ليكسير_توكين` | `pycparser.c_lexer.CLexer.token` | دالة |
| `باي_سي_بارسر_ك_ليكسير_C_ليكسير_ينبوت` | `pycparser.c_lexer.CLexer.input` | دالة |
| `باي_سي_بارسر_ك_ليكسير_توكين` | `pycparser.c_lexer.Token` | دالة |
