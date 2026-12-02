"""مولّد تلقائياً — مكتبة pycparser لـ APL.

محلل لغة C.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCPARSER_FUNCS = {
    "باي_سي_بارسر_است_ترانسفورمس_فيكس_اتوميك_سبيسيفيرس": "pycparser.ast_transforms.fix_atomic_specifiers",
    "باي_سي_بارسر_است_ترانسفورمس_فيكس_سويتش_كاسيس": "pycparser.ast_transforms.fix_switch_cases",
    "باي_سي_بارسر_بارس_ملف": "pycparser.parse_file",
    "باي_سي_بارسر_بريبروسيس_ملف": "pycparser.preprocess_file",
    "باي_سي_بارسر_ك_است_ID": "pycparser.c_ast.ID",
    "باي_سي_بارسر_ك_است_ID_تشيلدرين": "pycparser.c_ast.ID.children",
    "باي_سي_بارسر_ك_است_اتحاد": "pycparser.c_ast.Union",
    "باي_سي_بارسر_ك_است_اتحاد_تشيلدرين": "pycparser.c_ast.Union.children",
    "باي_سي_بارسر_ك_است_اتريبوت": "pycparser.c_ast.Attribute",
    "باي_سي_بارسر_ك_است_اتريبوت_تشيلدرين": "pycparser.c_ast.Attribute.children",
    "باي_سي_بارسر_ك_است_اتريبوت_ديكلاراتيون": "pycparser.c_ast.AttributeDeclaration",
    "باي_سي_بارسر_ك_است_اتريبوت_ديكلاراتيون_تشيلدرين": "pycparser.c_ast.AttributeDeclaration.children",
    "باي_سي_بارسر_ك_است_اتريبوت_سبيسيفير": "pycparser.c_ast.AttributeSpecifier",
    "باي_سي_بارسر_ك_است_اتريبوت_سبيسيفير_تشيلدرين": "pycparser.c_ast.AttributeSpecifier.children",
    "باي_سي_بارسر_ك_است_اتريبوتيد_ستاتيمينت": "pycparser.c_ast.AttributedStatement",
    "باي_سي_بارسر_ك_است_اتريبوتيد_ستاتيمينت_تشيلدرين": "pycparser.c_ast.AttributedStatement.children",
    "باي_سي_بارسر_ك_است_اتريبوتيد_نوع": "pycparser.c_ast.AttributedType",
    "باي_سي_بارسر_ك_است_اتريبوتيد_نوع_تشيلدرين": "pycparser.c_ast.AttributedType.children",
    "باي_سي_بارسر_ك_است_اري_ديسيجناتور": "pycparser.c_ast.ArrayDesignator",
    "باي_سي_بارسر_ك_است_اري_ديسيجناتور_تشيلدرين": "pycparser.c_ast.ArrayDesignator.children",
    "باي_سي_بارسر_ك_است_اري_ديكل": "pycparser.c_ast.ArrayDecl",
    "باي_سي_بارسر_ك_است_اري_ديكل_تشيلدرين": "pycparser.c_ast.ArrayDecl.children",
    "باي_سي_بارسر_ك_است_اري_ريف": "pycparser.c_ast.ArrayRef",
    "باي_سي_بارسر_ك_است_اري_ريف_تشيلدرين": "pycparser.c_ast.ArrayRef.children",
    "باي_سي_بارسر_ك_است_اسيجنمينت": "pycparser.c_ast.Assignment",
    "باي_سي_بارسر_ك_است_اسيجنمينت_تشيلدرين": "pycparser.c_ast.Assignment.children",
    "باي_سي_بارسر_ك_است_افتراضي": "pycparser.c_ast.Default",
    "باي_سي_بارسر_ك_است_افتراضي_تشيلدرين": "pycparser.c_ast.Default.children",
    "باي_سي_بارسر_ك_است_اليجناس": "pycparser.c_ast.Alignas",
    "باي_سي_بارسر_ك_است_اليجناس_تشيلدرين": "pycparser.c_ast.Alignas.children",
    "باي_سي_بارسر_ك_است_بارام_قائمة": "pycparser.c_ast.ParamList",
    "باي_سي_بارسر_ك_است_بارام_قائمة_تشيلدرين": "pycparser.c_ast.ParamList.children",
    "باي_سي_بارسر_ك_است_بتر_ديكل": "pycparser.c_ast.PtrDecl",
    "باي_سي_بارسر_ك_است_بتر_ديكل_تشيلدرين": "pycparser.c_ast.PtrDecl.children",
    "باي_سي_بارسر_ك_است_براجما": "pycparser.c_ast.Pragma",
    "باي_سي_بارسر_ك_است_براجما_تشيلدرين": "pycparser.c_ast.Pragma.children",
    "باي_سي_بارسر_ك_است_بريك": "pycparser.c_ast.Break",
    "باي_سي_بارسر_ك_است_بريك_تشيلدرين": "pycparser.c_ast.Break.children",
    "باي_سي_بارسر_ك_است_بيت_صحيح_نوع": "pycparser.c_ast.BitIntType",
    "باي_سي_بارسر_ك_است_بيت_صحيح_نوع_تشيلدرين": "pycparser.c_ast.BitIntType.children",
    "باي_سي_بارسر_ك_است_بيناري_وب": "pycparser.c_ast.BinaryOp",
    "باي_سي_بارسر_ك_است_بيناري_وب_تشيلدرين": "pycparser.c_ast.BinaryOp.children",
    "باي_سي_بارسر_ك_است_تيبيديف": "pycparser.c_ast.Typedef",
    "باي_سي_بارسر_ك_است_تيبيديف_تشيلدرين": "pycparser.c_ast.Typedef.children",
    "باي_سي_بارسر_ك_است_تيبينام": "pycparser.c_ast.Typename",
    "باي_سي_بارسر_ك_است_تيبينام_تشيلدرين": "pycparser.c_ast.Typename.children",
    "باي_سي_بارسر_ك_است_تيرناري_وب": "pycparser.c_ast.TernaryOp",
    "باي_سي_بارسر_ك_است_تيرناري_وب_تشيلدرين": "pycparser.c_ast.TernaryOp.children",
    "باي_سي_بارسر_ك_است_جوتو": "pycparser.c_ast.Goto",
    "باي_سي_بارسر_ك_است_جوتو_تشيلدرين": "pycparser.c_ast.Goto.children",
    "باي_سي_بارسر_ك_است_جينيريك_اسوسياتيون": "pycparser.c_ast.GenericAssociation",
    "باي_سي_بارسر_ك_است_جينيريك_اسوسياتيون_تشيلدرين": "pycparser.c_ast.GenericAssociation.children",
    "باي_سي_بارسر_ك_است_جينيريك_سيليكتيون": "pycparser.c_ast.GenericSelection",
    "باي_سي_بارسر_ك_است_جينيريك_سيليكتيون_تشيلدرين": "pycparser.c_ast.GenericSelection.children",
    "باي_سي_بارسر_ك_است_دو_وهيل": "pycparser.c_ast.DoWhile",
    "باي_سي_بارسر_ك_است_دو_وهيل_تشيلدرين": "pycparser.c_ast.DoWhile.children",
    "باي_سي_بارسر_ك_است_ديكل": "pycparser.c_ast.Decl",
    "باي_سي_بارسر_ك_است_ديكل_تشيلدرين": "pycparser.c_ast.Decl.children",
    "باي_سي_بارسر_ك_است_ديكل_قائمة": "pycparser.c_ast.DeclList",
    "باي_سي_بارسر_ك_است_ديكل_قائمة_تشيلدرين": "pycparser.c_ast.DeclList.children",
    "باي_سي_بارسر_ك_است_ريتورن": "pycparser.c_ast.Return",
    "باي_سي_بارسر_ك_است_ريتورن_تشيلدرين": "pycparser.c_ast.Return.children",
    "باي_سي_بارسر_ك_است_ستاتيك_اسيرت": "pycparser.c_ast.StaticAssert",
    "باي_سي_بارسر_ك_است_ستاتيك_اسيرت_تشيلدرين": "pycparser.c_ast.StaticAssert.children",
    "باي_سي_بارسر_ك_است_ستروكت": "pycparser.c_ast.Struct",
    "باي_سي_بارسر_ك_است_ستروكت_تشيلدرين": "pycparser.c_ast.Struct.children",
    "باي_سي_بارسر_ك_است_ستروكت_ريف": "pycparser.c_ast.StructRef",
    "باي_سي_بارسر_ك_است_ستروكت_ريف_تشيلدرين": "pycparser.c_ast.StructRef.children",
    "باي_سي_بارسر_ك_است_سويتش": "pycparser.c_ast.Switch",
    "باي_سي_بارسر_ك_است_سويتش_تشيلدرين": "pycparser.c_ast.Switch.children",
    "باي_سي_بارسر_ك_است_فور": "pycparser.c_ast.For",
    "باي_سي_بارسر_ك_است_فور_تشيلدرين": "pycparser.c_ast.For.children",
    "باي_سي_بارسر_ك_است_فونك_استدعاء": "pycparser.c_ast.FuncCall",
    "باي_سي_بارسر_ك_است_فونك_استدعاء_تشيلدرين": "pycparser.c_ast.FuncCall.children",
    "باي_سي_بارسر_ك_است_فونك_ديف": "pycparser.c_ast.FuncDef",
    "باي_سي_بارسر_ك_است_فونك_ديف_تشيلدرين": "pycparser.c_ast.FuncDef.children",
    "باي_سي_بارسر_ك_است_فونك_ديكل": "pycparser.c_ast.FuncDecl",
    "باي_سي_بارسر_ك_است_فونك_ديكل_تشيلدرين": "pycparser.c_ast.FuncDecl.children",
    "باي_سي_بارسر_ك_است_كاس": "pycparser.c_ast.Case",
    "باي_سي_بارسر_ك_است_كاس_تشيلدرين": "pycparser.c_ast.Case.children",
    "باي_سي_بارسر_ك_است_كاست": "pycparser.c_ast.Cast",
    "باي_سي_بارسر_ك_است_كاست_تشيلدرين": "pycparser.c_ast.Cast.children",
    "باي_سي_بارسر_ك_است_كومباوند": "pycparser.c_ast.Compound",
    "باي_سي_بارسر_ك_است_كومباوند_تشيلدرين": "pycparser.c_ast.Compound.children",
    "باي_سي_بارسر_ك_است_كومباوند_ليتيرال": "pycparser.c_ast.CompoundLiteral",
    "باي_سي_بارسر_ك_است_كومباوند_ليتيرال_تشيلدرين": "pycparser.c_ast.CompoundLiteral.children",
    "باي_سي_بارسر_ك_است_كونتينوي": "pycparser.c_ast.Continue",
    "باي_سي_بارسر_ك_است_كونتينوي_تشيلدرين": "pycparser.c_ast.Continue.children",
    "باي_سي_بارسر_ك_است_كونستانت": "pycparser.c_ast.Constant",
    "باي_سي_بارسر_ك_است_كونستانت_تشيلدرين": "pycparser.c_ast.Constant.children",
    "باي_سي_بارسر_ك_است_لابيل": "pycparser.c_ast.Label",
    "باي_سي_بارسر_ك_است_لابيل_تشيلدرين": "pycparser.c_ast.Label.children",
    "باي_سي_بارسر_ك_است_ملف_AST": "pycparser.c_ast.FileAST",
    "باي_سي_بارسر_ك_است_ملف_AST_تشيلدرين": "pycparser.c_ast.FileAST.children",
    "باي_سي_بارسر_ك_است_ناميد_ينيتياليزير": "pycparser.c_ast.NamedInitializer",
    "باي_سي_بارسر_ك_است_ناميد_ينيتياليزير_تشيلدرين": "pycparser.c_ast.NamedInitializer.children",
    "باي_سي_بارسر_ك_است_نود": "pycparser.c_ast.Node",
    "باي_سي_بارسر_ك_است_نود_تشيلدرين": "pycparser.c_ast.Node.children",
    "باي_سي_بارسر_ك_است_نود_شو": "pycparser.c_ast.Node.show",
    "باي_سي_بارسر_ك_است_نود_فيسيتور": "pycparser.c_ast.NodeVisitor",
    "باي_سي_بارسر_ك_است_نود_فيسيتور_جينيريك_فيسيت": "pycparser.c_ast.NodeVisitor.generic_visit",
    "باي_سي_بارسر_ك_است_نود_فيسيتور_فيسيت": "pycparser.c_ast.NodeVisitor.visit",
    "باي_سي_بارسر_ك_است_نوع_ديكل": "pycparser.c_ast.TypeDecl",
    "باي_سي_بارسر_ك_است_نوع_ديكل_تشيلدرين": "pycparser.c_ast.TypeDecl.children",
    "باي_سي_بارسر_ك_است_نوع_من": "pycparser.c_ast.TypeOf",
    "باي_سي_بارسر_ك_است_نوع_من_تشيلدرين": "pycparser.c_ast.TypeOf.children",
    "باي_سي_بارسر_ك_است_وناري_وب": "pycparser.c_ast.UnaryOp",
    "باي_سي_بارسر_ك_است_وناري_وب_تشيلدرين": "pycparser.c_ast.UnaryOp.children",
    "باي_سي_بارسر_ك_است_وهيل": "pycparser.c_ast.While",
    "باي_سي_بارسر_ك_است_وهيل_تشيلدرين": "pycparser.c_ast.While.children",
    "باي_سي_بارسر_ك_است_يدينتيفير_نوع": "pycparser.c_ast.IdentifierType",
    "باي_سي_بارسر_ك_است_يدينتيفير_نوع_تشيلدرين": "pycparser.c_ast.IdentifierType.children",
    "باي_سي_بارسر_ك_است_يف": "pycparser.c_ast.If",
    "باي_سي_بارسر_ك_است_يف_تشيلدرين": "pycparser.c_ast.If.children",
    "باي_سي_بارسر_ك_است_يكسبر_قائمة": "pycparser.c_ast.ExprList",
    "باي_سي_بارسر_ك_است_يكسبر_قائمة_تشيلدرين": "pycparser.c_ast.ExprList.children",
    "باي_سي_بارسر_ك_است_يليبسيس_بارام": "pycparser.c_ast.EllipsisParam",
    "باي_سي_بارسر_ك_است_يليبسيس_بارام_تشيلدرين": "pycparser.c_ast.EllipsisParam.children",
    "باي_سي_بارسر_ك_است_يمبتي_ستاتيمينت": "pycparser.c_ast.EmptyStatement",
    "باي_سي_بارسر_ك_است_يمبتي_ستاتيمينت_تشيلدرين": "pycparser.c_ast.EmptyStatement.children",
    "باي_سي_بارسر_ك_است_ينفيريد_نوع": "pycparser.c_ast.InferredType",
    "باي_سي_بارسر_ك_است_ينفيريد_نوع_تشيلدرين": "pycparser.c_ast.InferredType.children",
    "باي_سي_بارسر_ك_است_ينوم": "pycparser.c_ast.Enum",
    "باي_سي_بارسر_ك_است_ينوم_تشيلدرين": "pycparser.c_ast.Enum.children",
    "باي_سي_بارسر_ك_است_ينوميراتور": "pycparser.c_ast.Enumerator",
    "باي_سي_بارسر_ك_است_ينوميراتور_تشيلدرين": "pycparser.c_ast.Enumerator.children",
    "باي_سي_بارسر_ك_است_ينوميراتور_قائمة": "pycparser.c_ast.EnumeratorList",
    "باي_سي_بارسر_ك_است_ينوميراتور_قائمة_تشيلدرين": "pycparser.c_ast.EnumeratorList.children",
    "باي_سي_بارسر_ك_است_ينيت_قائمة": "pycparser.c_ast.InitList",
    "باي_سي_بارسر_ك_است_ينيت_قائمة_تشيلدرين": "pycparser.c_ast.InitList.children",
    "باي_سي_بارسر_ك_بارسير_C_بارسير": "pycparser.c_parser.CParser",
    "باي_سي_بارسر_ك_بارسير_C_بارسير_بارس": "pycparser.c_parser.CParser.parse",
    "باي_سي_بارسر_ك_بارسير_بارس_خطأ": "pycparser.c_parser.ParseError",
    "باي_سي_بارسر_ك_بارسير_كورد": "pycparser.c_parser.Coord",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور": "pycparser.c_generator.CGenerator",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_جينيريك_فيسيت": "pycparser.c_generator.CGenerator.generic_visit",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت": "pycparser.c_generator.CGenerator.visit",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ID": "pycparser.c_generator.CGenerator.visit_ID",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اتحاد": "pycparser.c_generator.CGenerator.visit_Union",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اتريبوت": "pycparser.c_generator.CGenerator.visit_Attribute",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اتريبوت_ديكلاراتيون": "pycparser.c_generator.CGenerator.visit_AttributeDeclaration",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اتريبوت_سبيسيفير": "pycparser.c_generator.CGenerator.visit_AttributeSpecifier",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اتريبوتيد_ستاتيمينت": "pycparser.c_generator.CGenerator.visit_AttributedStatement",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اتريبوتيد_نوع": "pycparser.c_generator.CGenerator.visit_AttributedType",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اري_ديسيجناتور": "pycparser.c_generator.CGenerator.visit_ArrayDesignator",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اري_ديكل": "pycparser.c_generator.CGenerator.visit_ArrayDecl",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اري_ريف": "pycparser.c_generator.CGenerator.visit_ArrayRef",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اسيجنمينت": "pycparser.c_generator.CGenerator.visit_Assignment",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_افتراضي": "pycparser.c_generator.CGenerator.visit_Default",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_اليجناس": "pycparser.c_generator.CGenerator.visit_Alignas",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_بارام_قائمة": "pycparser.c_generator.CGenerator.visit_ParamList",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_بتر_ديكل": "pycparser.c_generator.CGenerator.visit_PtrDecl",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_براجما": "pycparser.c_generator.CGenerator.visit_Pragma",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_بريك": "pycparser.c_generator.CGenerator.visit_Break",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_بيت_صحيح_نوع": "pycparser.c_generator.CGenerator.visit_BitIntType",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_بيناري_وب": "pycparser.c_generator.CGenerator.visit_BinaryOp",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_تيبيديف": "pycparser.c_generator.CGenerator.visit_Typedef",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_تيبينام": "pycparser.c_generator.CGenerator.visit_Typename",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_تيرناري_وب": "pycparser.c_generator.CGenerator.visit_TernaryOp",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_جوتو": "pycparser.c_generator.CGenerator.visit_Goto",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_جينيريك_اسوسياتيون": "pycparser.c_generator.CGenerator.visit_GenericAssociation",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_جينيريك_سيليكتيون": "pycparser.c_generator.CGenerator.visit_GenericSelection",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_دو_وهيل": "pycparser.c_generator.CGenerator.visit_DoWhile",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ديكل": "pycparser.c_generator.CGenerator.visit_Decl",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ديكل_قائمة": "pycparser.c_generator.CGenerator.visit_DeclList",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ريتورن": "pycparser.c_generator.CGenerator.visit_Return",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ستاتيك_اسيرت": "pycparser.c_generator.CGenerator.visit_StaticAssert",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ستروكت": "pycparser.c_generator.CGenerator.visit_Struct",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ستروكت_ريف": "pycparser.c_generator.CGenerator.visit_StructRef",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_سويتش": "pycparser.c_generator.CGenerator.visit_Switch",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_فور": "pycparser.c_generator.CGenerator.visit_For",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_فونك_استدعاء": "pycparser.c_generator.CGenerator.visit_FuncCall",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_فونك_ديف": "pycparser.c_generator.CGenerator.visit_FuncDef",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_فونك_ديكل": "pycparser.c_generator.CGenerator.visit_FuncDecl",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_كاس": "pycparser.c_generator.CGenerator.visit_Case",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_كاست": "pycparser.c_generator.CGenerator.visit_Cast",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_كومباوند": "pycparser.c_generator.CGenerator.visit_Compound",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_كومباوند_ليتيرال": "pycparser.c_generator.CGenerator.visit_CompoundLiteral",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_كونتينوي": "pycparser.c_generator.CGenerator.visit_Continue",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_كونستانت": "pycparser.c_generator.CGenerator.visit_Constant",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_لابيل": "pycparser.c_generator.CGenerator.visit_Label",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ملف_AST": "pycparser.c_generator.CGenerator.visit_FileAST",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ناميد_ينيتياليزير": "pycparser.c_generator.CGenerator.visit_NamedInitializer",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_نوع_ديكل": "pycparser.c_generator.CGenerator.visit_TypeDecl",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_نوع_من": "pycparser.c_generator.CGenerator.visit_TypeOf",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_وناري_وب": "pycparser.c_generator.CGenerator.visit_UnaryOp",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_وهيل": "pycparser.c_generator.CGenerator.visit_While",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_يدينتيفير_نوع": "pycparser.c_generator.CGenerator.visit_IdentifierType",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_يف": "pycparser.c_generator.CGenerator.visit_If",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_يكسبر_قائمة": "pycparser.c_generator.CGenerator.visit_ExprList",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_يليبسيس_بارام": "pycparser.c_generator.CGenerator.visit_EllipsisParam",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_يمبتي_ستاتيمينت": "pycparser.c_generator.CGenerator.visit_EmptyStatement",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ينفيريد_نوع": "pycparser.c_generator.CGenerator.visit_InferredType",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ينوم": "pycparser.c_generator.CGenerator.visit_Enum",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ينوميراتور": "pycparser.c_generator.CGenerator.visit_Enumerator",
    "باي_سي_بارسر_ك_جينيراتور_C_جينيراتور_فيسيت_ينيت_قائمة": "pycparser.c_generator.CGenerator.visit_InitList",
    "باي_سي_بارسر_ك_ليكسير_C_ليكسير": "pycparser.c_lexer.CLexer",
    "باي_سي_بارسر_ك_ليكسير_C_ليكسير_توكين": "pycparser.c_lexer.CLexer.token",
    "باي_سي_بارسر_ك_ليكسير_C_ليكسير_ينبوت": "pycparser.c_lexer.CLexer.input",
    "باي_سي_بارسر_ك_ليكسير_توكين": "pycparser.c_lexer.Token",
}

PYCPARSER_CONSTS = {
}

IMPORT_MODULES = ['pycparser', 'pycparser.ast_transforms', 'pycparser.c_ast', 'pycparser.c_generator', 'pycparser.c_lexer', 'pycparser.c_parser']
IMPORT_CHECK = r"(?<![\w.])(?:pycparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCPARSER_HELP = [
    "# pycparser - محلل لغة C",
]

_PYCPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCPARSER_CONSTS:
        return PYCPARSER_CONSTS[word]
    if word in PYCPARSER_FUNCS:
        return PYCPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCPARSER_TOKEN.sub(_pycparser_replace, text)
